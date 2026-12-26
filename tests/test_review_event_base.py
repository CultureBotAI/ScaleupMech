"""Trusted event boundaries exercised with real committed review histories."""
import copy
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from test_record_review_contract import reviews as canonical_reviews
from test_record_review_contract import sample as canonical_sample

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "scripts/check_review_event_base.py"
CHECKER = ROOT / "scripts/record_review.py"


@pytest.fixture(scope="module")
def reviews():
    return canonical_reviews.__wrapped__()


@pytest.fixture
def sample(tmp_path, reviews):
    return canonical_sample.__wrapped__(tmp_path, reviews)


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def commit(root, message):
    git(root, "add", "-A")
    git(root, "commit", "-m", message)
    return git(root, "rev-parse", "HEAD")


def event(name, base, head):
    if name == "pull_request":
        return {"pull_request": {"base": {"sha": base}}}
    if name == "merge_group":
        return {"merge_group": {"base_sha": base}}
    return {"before": base, "after": head, "created": base == "0" * 40, "deleted": False}


def invoke(root, name, payload):
    event_path = root.parent / "event.json"
    event_path.write_text(json.dumps(payload))
    env_file = root.parent / "github-env"
    result = subprocess.run([sys.executable, str(HELPER), "--root", str(root),
                             "--event-name", name, "--event-path", str(event_path),
                             "--env-file", str(env_file), "--no-fetch"],
                            capture_output=True, text=True,
                            env={**os.environ, "RECORD_REVIEW_BASE": "HEAD"})
    return result, env_file


@pytest.fixture
def committed_review(sample, reviews):
    root, record = sample
    initial = git(root, "rev-parse", "HEAD")
    record["source"]["state"] = "git_commit"
    reviews.save_review(root, record)
    reviewed = commit(root, "Commit immutable review pair")
    return root, initial, reviewed


@pytest.mark.parametrize("name", ["pull_request", "merge_group", "push"])
def test_verified_event_base_is_exported_before_native_checks(committed_review, name):
    root, initial, head = committed_review
    result, env_file = invoke(root, name, event(name, initial, head))
    assert result.returncode == 0, result.stderr
    assert env_file.read_text() == f"RECORD_REVIEW_BASE={initial}\n"
    assert json.loads(result.stdout)["base"] == initial


@pytest.mark.parametrize("name", ["pull_request", "merge_group", "push"])
def test_committed_review_deletion_fails_at_trusted_event_base(committed_review, name):
    root, _, reviewed = committed_review
    shutil.rmtree(root / "reviews")  # Fresh checkout does not retain empty directories.
    head = commit(root, "Delete previously committed review")
    default = subprocess.run([sys.executable, str(ROOT / "scripts/record_review.py"),
                              "--repo-root", str(root), "check", "--base", "HEAD"],
                             capture_output=True, text=True)
    assert default.returncode == 0  # The event boundary, not current-file validation, matters.
    result, env_file = invoke(root, name, event(name, reviewed, head))
    assert result.returncode != 0
    assert not env_file.exists()


def test_first_branch_push_checks_earlier_review_ancestry(committed_review):
    root, _, _ = committed_review
    shutil.rmtree(root / "reviews")
    commit(root, "Delete review before first publication")
    (root / "unrelated.txt").write_text("A later commit conceals deletion from HEAD parent checks.\n")
    head = commit(root, "Unrelated later work")
    result, env_file = invoke(root, "push", event("push", "0" * 40, head))
    assert result.returncode != 0
    assert not env_file.exists()


def test_first_branch_push_without_review_history_is_explicitly_valid(sample):
    root, _ = sample
    head = git(root, "rev-parse", "HEAD")
    result, env_file = invoke(root, "push", event("push", "0" * 40, head))
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["initial_branch_push"] is True
    assert env_file.read_text() == f"RECORD_REVIEW_BASE={head}\n"


@pytest.mark.parametrize("payload", [
    {}, {"pull_request": {"base": {"sha": "main"}}},
    {"pull_request": {"base": {"sha": "0" * 40}}},
    {"pull_request": {"base": {"sha": "e" * 40}}},
])
def test_absent_malformed_zero_or_unavailable_pr_base_fails_closed(sample, payload):
    root, _ = sample
    result, env_file = invoke(root, "pull_request", payload)
    assert result.returncode != 0
    assert not env_file.exists()


def test_zero_push_without_created_branch_attestation_fails(sample):
    root, _ = sample
    payload = event("push", "0" * 40, git(root, "rev-parse", "HEAD"))
    payload["created"] = False
    result, env_file = invoke(root, "push", payload)
    assert result.returncode != 0
    assert not env_file.exists()


def test_initial_push_requires_complete_history(sample):
    root, _ = sample
    head = git(root, "rev-parse", "HEAD")
    (root / ".git/shallow").write_text(head + "\n")
    result, env_file = invoke(root, "push", event("push", "0" * 40, head))
    assert result.returncode != 0
    assert not env_file.exists()


def test_review_base_workflow_binding_is_unconditional_and_precedes_gate():
    workflow = yaml.load((ROOT / ".github/workflows/validate-strict.yaml").read_text(),
                         Loader=yaml.BaseLoader)
    steps = workflow["jobs"]["validate-strict"]["steps"]
    bindings = [i for i, step in enumerate(steps) if step.get("run") == "just check-review-event-base"]
    assert len(bindings) == 1
    assert "if" not in steps[bindings[0]]
    assert bindings[0] < next(i for i, step in enumerate(steps) if step.get("run") == "just check")
    recipe = (ROOT / "justfile").read_text().split("check-review-event-base:", 1)[1].split("\n\n", 1)[0]
    assert "uv run --locked python scripts/check_review_event_base.py" in recipe


def test_unavailable_event_base_fetches_and_reverifies_exact_commit(monkeypatch, tmp_path):
    spec = importlib.util.spec_from_file_location("native_review_event", HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    revision = "a" * 40
    calls = []

    def fake_git(root, *args):
        calls.append(args)
        if len(calls) == 1:
            raise ValueError("not fetched")
        return revision if args[0] == "rev-parse" else ""

    monkeypatch.setattr(module, "git", fake_git)
    module.verify_commit(tmp_path, revision, fetch=True)
    assert calls == [
        ("rev-parse", "--verify", "--end-of-options", revision + "^{commit}"),
        ("fetch", "--no-tags", "origin", revision),
        ("rev-parse", "--verify", "--end-of-options", revision + "^{commit}"),
    ]


def test_fetch_success_without_exact_commit_is_not_accepted(monkeypatch, tmp_path):
    spec = importlib.util.spec_from_file_location("native_review_event_wrong_fetch", HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    calls = []

    def fake_git(root, *args):
        calls.append(args)
        if len(calls) == 1:
            raise ValueError("not fetched")
        return "b" * 40 if args[0] == "rev-parse" else ""

    monkeypatch.setattr(module, "git", fake_git)
    with pytest.raises(ValueError, match="exact requested commit"):
        module.verify_commit(tmp_path, "a" * 40, fetch=True)


@pytest.fixture
def candidate():
    spec = importlib.util.spec_from_file_location('candidate_event_boundary', HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assert_event_result(root, initial, head, expected):
    result, env_file = invoke(root, 'pull_request', event('pull_request', initial, head))
    assert (result.returncode == 0) == expected, result.stderr
    assert env_file.exists() == expected
    if expected:
        assert env_file.read_text() == f'RECORD_REVIEW_BASE={initial}\n'


def test_registry_runs_once_for_many_history_boundaries(committed_review, reviews, candidate, monkeypatch):
    root, initial, _ = committed_review
    prior = reviews.read_review(root, reviews.review_paths(root)[0])
    for number in range(1, 4):
        record = copy.deepcopy(prior)
        record['review_id'] = f'20260101T000000Z-additional-review-{number}'
        record['source'] = reviews.inspect_source(root, record['targets'])['source']
        record['source']['state'] = 'git_commit'
        reviews.save_review(root, record)
        head = commit(root, f'Add independent immutable bundle {number}')
    calls = []
    real = subprocess.run

    def observed(argv, *args, **kwargs):
        calls.append(argv)
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, 'run', observed)
    result = candidate.check_event(root, 'pull_request', event('pull_request', initial, head),
        root.parent / 'count-env', fetch=False)
    registry = [argv for argv in calls if len(argv) > 4 and argv[1].endswith('record_review.py')
                and '--repo-root' in argv]
    assert len(registry) == 1
    assert len(result['checked_bases']) == 5
    assert result['checked_review_versions'] == 8
    blobs = [argv for argv in calls if argv[:3] == ['git', '-C', str(root)]
             and argv[3:5] == ['cat-file', 'blob']]
    assert len(blobs) == 8


def test_intermediate_creation_then_deletion_is_rejected(committed_review):
    root, initial, _ = committed_review
    git(root, 'rm', '-r', 'reviews')
    head = commit(root, 'Delete the newly created review before the event ends')
    assert_event_result(root, initial, head, False)


def test_rewrite_then_restore_still_checks_intermediate_version(committed_review, reviews):
    root, initial, _ = committed_review
    path = root / reviews.review_paths(root)[0]
    old = path.read_bytes(), path.with_name('review.md').read_bytes()
    review = reviews.load_document(old[0])
    review['summary'] = 'A different intermediate observation.'
    path.write_text(reviews._dump_document(review))
    path.with_name('review.md').write_text(reviews.render_markdown(review))
    commit(root, 'Rewrite review to a different internally valid version')
    path.write_bytes(old[0])
    path.with_name('review.md').write_bytes(old[1])
    head = commit(root, 'Restore original endpoint bytes')
    assert_event_result(root, initial, head, False)


def test_delete_then_restore_preserves_canonical_retained_byte_semantics(committed_review):
    root, initial, reviewed = committed_review
    git(root, 'rm', '-r', 'reviews')
    commit(root, 'Temporary deletion')
    git(root, 'checkout', reviewed, '--', 'reviews')
    head = commit(root, 'Restore the same immutable review bytes')
    assert_event_result(root, initial, head, True)


def test_ignored_retained_files_are_checked_even_when_absent_from_head(committed_review):
    root, initial, _ = committed_review
    git(root, 'rm', '-r', '--cached', 'reviews')
    (root / '.gitignore').write_text('reviews/\n')
    head = commit(root, 'Stop tracking but keep all actual retained bytes')
    assert not git(root, 'ls-tree', '-r', '--name-only', head, '--', 'reviews')
    assert list((root / 'reviews').rglob('review.yaml'))
    assert_event_result(root, initial, head, True)


def test_current_ignored_incomplete_bundle_still_fails_registry(sample):
    root, _ = sample
    initial = git(root, 'rev-parse', 'HEAD')
    (root / '.gitignore').write_text('reviews/\n')
    path = root / 'reviews/structured/ignored/review.yaml'
    path.parent.mkdir(parents=True)
    path.write_text('invalid: review\n')
    result, env_file = invoke(root, 'pull_request', event('pull_request', initial, initial))
    assert result.returncode != 0 and not env_file.exists()
    assert 'incomplete or unexpected review bundle' in result.stderr


def test_mode_is_checked_before_repeated_blob_is_deduplicated(committed_review, reviews):
    root, initial, _ = committed_review
    relative = reviews.review_paths(root)[0]
    blob = git(root, 'rev-parse', 'HEAD:' + relative)
    git(root, 'update-index', '--cacheinfo', f'120000,{blob},{relative}')
    git(root, 'commit', '-m', 'Intermediate nonregular historical review entry')
    git(root, 'update-index', '--cacheinfo', f'100644,{blob},{relative}')
    git(root, 'commit', '-m', 'Restore regular mode without changing blob')
    head = git(root, 'rev-parse', 'HEAD')
    assert_event_result(root, initial, head, False)


def baseline(root, paths):
    for relative, raw in paths.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    return commit(root, 'Commit retained-byte fixture')


def test_identical_blob_at_other_path_does_not_hide_missing_file(sample, candidate):
    root, _ = sample
    first = 'reviews/structured/a/review.yaml'
    second = 'reviews/structured/b/review.yaml'
    head = baseline(root, {first: b'identical bytes', second: b'identical bytes'})
    (root / second).unlink()
    with pytest.raises(ValueError, match='missing or unsafe'):
        candidate.check_retained_history(root, [head], CHECKER)


@pytest.mark.parametrize('directory_link', [False, True])
def test_actual_retained_symlinks_are_refused(sample, candidate, directory_link):
    root, _ = sample
    relative = 'reviews/structured/a/review.yaml'
    head = baseline(root, {relative: b'identical bytes'})
    original = root / relative
    if directory_link:
        directory = original.parent
        moved = root / 'actual-directory'
        directory.rename(moved)
        directory.symlink_to(moved, target_is_directory=True)
    else:
        target = root / 'actual-bytes'
        original.rename(target)
        original.symlink_to(target)
    with pytest.raises(ValueError, match='missing or unsafe'):
        candidate.check_retained_history(root, [head], CHECKER)


@pytest.mark.parametrize('excess', [0, 1])
def test_historical_byte_limit_boundary(sample, candidate, monkeypatch, excess):
    root, _ = sample
    path = root / 'reviews/structured/a/review.yaml'
    path.parent.mkdir(parents=True)
    with path.open('wb') as stream:
        stream.truncate(32 * 1024 * 1024 + excess)
    head = commit(root, 'Sparse disposable byte-limit fixture')
    blob_reads = []
    real = candidate.git_bytes

    def observed(directory, *args):
        if args[:2] == ('cat-file', 'blob'):
            blob_reads.append(args)
        return real(directory, *args)

    monkeypatch.setattr(candidate, 'git_bytes', observed)
    if excess:
        with pytest.raises(ValueError):
            candidate.check_retained_history(root, [head], CHECKER)
        assert not blob_reads  # Oversize historical content is rejected before loading it.
    else:
        assert candidate.check_retained_history(root, [head], CHECKER) == 1
        assert len(blob_reads) == 1


def test_unsafe_historical_path_is_rejected(sample, candidate):
    root, _ = sample
    head = baseline(root, {'reviews/structured/a/question?.txt': b'bytes'})
    with pytest.raises(ValueError, match='unsafe repository-relative path'):
        candidate.check_retained_history(root, [head], CHECKER)


@pytest.mark.parametrize('args', [
    ('ls-tree', '-r', '-z', '-l', 'HEAD', '--', 'reviews/structured'),
    ('cat-file', 'blob', 'a' * 40),
])
@pytest.mark.parametrize('inherited', ['absent', 'hostile'])
def test_historical_git_reads_disable_lazy_fetch_and_prompts(candidate, monkeypatch, tmp_path, args, inherited):
    # A failed assertion must never render the host's credentials in kwargs.
    environment = {'SCALEUP_HISTORY_TEST_SENTINEL': 'preserved'}
    if inherited == 'hostile':
        environment.update(GIT_NO_LAZY_FETCH='0', GIT_TERMINAL_PROMPT='1')
    monkeypatch.setattr(candidate, 'os', type('Environment', (), {'environ': environment}))
    raw = b'retained\x00raw bytes\n'
    calls = []

    def observed(argv, **kwargs):
        calls.append(argv)
        assert argv == ['git', '-C', str(tmp_path), *args]
        env = kwargs.get('env') or {}
        assert env.get('GIT_NO_LAZY_FETCH') == '1', 'historical reads must disable lazy fetching'
        assert env.get('GIT_TERMINAL_PROMPT') == '0', 'historical reads must disable terminal prompts'
        assert env['SCALEUP_HISTORY_TEST_SENTINEL'] == 'preserved'
        assert kwargs['capture_output'] is True and kwargs['timeout'] == 60
        return subprocess.CompletedProcess(argv, 0, raw, b'')

    monkeypatch.setattr(subprocess, 'run', observed)
    assert candidate.git_bytes(tmp_path, *args) == raw
    assert len(calls) == 1

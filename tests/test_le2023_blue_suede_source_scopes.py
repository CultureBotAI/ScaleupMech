"""Figure 3 source contract for Blue Suede issue #127.

Primary: https://doi.org/10.3390/plants12152752, printed p. 5, panels A–C.
Vented Magenta BM-D6 is fg/ghi/fg; neighboring glass-jar BM-D6 is h/i/g.
These are printed statistical groups, not values estimated from bar heights.
"""
import json
import re
from pathlib import Path


RECORD = (Path(__file__).resolve().parents[1] / 'data/scale_transfers'
          / 'vaccinium-hybrid-blue-suede-le2023-shoot-induction-scale-transfer.yaml')
GROUPS = re.compile(
    r'Figure 3 groups for shoot number, length and leaves are respectively '
    r'([a-z]+), ([a-z]+), ([a-z]+)\.'
)


def assert_printed_figure3_groups(record):
    conditions = {c['condition_id']: c for c in record['conditions']}
    expected = {
        'blue-suede-mult-magenta-vented-bm-d6': ('fg', 'ghi', 'fg'),
        'blue-suede-mult-glass-jar-bm-d6': ('h', 'i', 'g'),
    }
    for condition_id, letters in expected.items():
        condition = conditions[condition_id]
        match = GROUPS.search(condition['description'])
        assert match is not None, (condition_id, 'missing printed groups')
        assert match.groups() == letters, (condition_id, match.groups(), letters)
        matching_claims = [e['claim'] for e in condition['evidence'] if GROUPS.search(e['claim'])]
        assert matching_claims, (condition_id, 'group evidence missing')
        assert all(GROUPS.search(claim).groups() == letters for claim in matching_claims)
        assert all(any(e['claim'] == claim for e in record['evidence']) for claim in matching_claims)


def test_figure3_vented_magenta_and_glass_jar_groups_remain_distinct():
    assert_printed_figure3_groups(json.loads(RECORD.read_text()))


# Source contract for issue #128: primary pp. 2–3 (§§2.1–2.2) and p. 9 (§4.2).
SOURCE = 'https://doi.org/10.3390/plants12152752'


def _source_claims(evidence, required, locator):
    matches = [e for e in evidence if e['reference'] == SOURCE
               and locator in e['locator']
               and all(text in e['claim'] for text in required)]
    assert matches, (required, locator)
    return matches


def assert_initial_explant_denominator(record):
    measurements = {m['measurement_id']: m for m in record['measurements']}
    expected = {
        'blue-suede-mult-glass-jar-wpm-b1-shoots': '4.97 ± 0.40',
        'blue-suede-mult-glass-jar-bm-d6-shoots': '0.63 ± 0.13',
    }
    for measurement_id, literal in expected.items():
        measurement = measurements[measurement_id]
        quantity = measurement['quantity']
        assert quantity['reported_value'] == literal
        assert quantity['unit'] == 'shoots per explant'
        for text in (quantity['basis'], measurement['sampling_context']):
            assert 'per initial explant' in text, measurement_id
            assert 'four-week' in text or 'four weeks' in text, measurement_id
        support = _source_claims(quantity['evidence'], ['per initial explant'], '§4.2')
        assert all(e in record['evidence'] for e in support)
    comparison = next(c for c in record['comparisons']
                      if c['comparison_id'] == 'blue-suede-multiplication-glass-jar-shoots')
    assert set(comparison['measurement_ids']) == set(expected)
    assert 'per initial explant' in comparison['comparability_basis']
    assert comparison['comparability'] == 'SOURCE_REPORTED_DIFFERENT'
    support = _source_claims(comparison['evidence'], ['per initial explant'], '§4.2')
    assert all(e in record['evidence'] for e in support)
    # The shoot-count denominator must not be assigned to length or leaf observations.
    for measurement in record['measurements']:
        if '-mult-' in measurement['condition_id'] and measurement['measurement_id'] not in expected:
            assert 'per initial explant' not in measurement['quantity']['basis']
            assert 'per initial explant' not in measurement['sampling_context']


def assert_multiplication_ranking_and_tib_exception(record):
    conditions = [c for c in record['conditions'] if '-mult-' in c['condition_id']]
    assert len(conditions) == 18
    required = ['WPM-B1, then WPM-B2, then BM-D6', 'TIB exception',
                'WPM-B2 has the lowest shoot count', 'BM-D6 de', 'WPM-B2 ef',
                'shared e', 'not a claim that each contrast is significant',
                'does not support a significant difference']
    for evidence in [c['evidence'] for c in conditions] + [record['process_context']['evidence']]:
        support = _source_claims(evidence, required, '§2.2')
        assert all(e in record['evidence'] for e in support)


def assert_separate_early_sprouting_event(record):
    conditions = [c for c in record['conditions']
                  if all(stage not in c['condition_id'] for stage in ('-mult-', '-root-', '-continuous-'))]
    assert len(conditions) == 9
    required = ['axillary buds after 3–4 weeks', 'all tested medium/system combinations',
                'separate from the four-week Figure 2', 'eight-week Methods',
                'no sprouting percentage', 'does not resolve that endpoint timing conflict']
    for condition in conditions:
        assert 'four weeks' in condition['description']
        assert 'eight weeks' in condition['description']
    for evidence in [c['evidence'] for c in conditions] + [record['process_context']['evidence']]:
        support = _source_claims(evidence, required, '§2.1')
        assert all(e in record['evidence'] for e in support)


def test_glass_jar_shoot_counts_retain_initial_explant_basis():
    assert_initial_explant_denominator(json.loads(RECORD.read_text()))


def test_multiplication_ranking_keeps_tib_exception_and_statistical_limit():
    assert_multiplication_ranking_and_tib_exception(json.loads(RECORD.read_text()))


def test_early_sprouting_keeps_separate_establishment_clocks():
    assert_separate_early_sprouting_event(json.loads(RECORD.read_text()))

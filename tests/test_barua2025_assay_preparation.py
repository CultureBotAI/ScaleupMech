"""Barua VM31C assay preparation contract, issue #129.

Primary DOI 10.1007/s10725-025-01293-8, printed p. 808:
Preparation of leaf extracts assigns GR/PAC/TPC/TAA/TFC/anthocyanins to
acidified aqueous acetone. Antioxidant enzymes assigns CAT/SOD to cold
Tris/DTT/sucrose buffer, with supernatant storage at −80 °C.
"""
import json
import re
import unicodedata
from pathlib import Path


RECORD = (Path(__file__).resolve().parents[1] / 'data/scale_transfers'
          / 'vaccinium-membranaceum-vm31c-barua2025-shoot-count-scale-transfer.yaml')
SOURCE = 'https://doi.org/10.1007/s10725-025-01293-8'
SAMPLES = tuple('vm31c-biochemical-' + x for x in
                ('greenhouse', 'leaf-culture', 'sigma', 'growtek', 'rita'))
COHORT = 'vm31c-biochemical-association-cohort'
ACETONE = ('500 mg', '80% aqueous acetone', '0.2% formic acid', '1:4 (g:ml)',
           '13,000 rpm', '15 min', '30 min', '4 °c')
BUFFER = ('0.5 g', '4 ml', '50 mm tris', 'ph 8.0', '15 mm dtt', '0.1 m sucrose',
          '13,000 g', '30 min', '4 °c', '-80 °c')


def _normalize(text):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', text).replace('−', '-')).casefold()


def _contains(text, markers):
    normalized = _normalize(text)
    return all(marker in normalized for marker in markers)


def _evidence(evidence, markers):
    return [e for e in evidence if e['reference'] == SOURCE and '808' in e['locator']
            and _contains(e['claim'], markers)]


def assert_two_sample_preparations(record):
    conditions = {c['condition_id']: c for c in record['conditions']}
    for cid in SAMPLES:
        condition = conditions[cid]
        for route in (ACETONE, BUFFER):
            assert _contains(condition['description'], route), (cid, 'sample preparation missing')
            claims = _evidence(condition['evidence'], route)
            assert claims, (cid, 'preparation evidence missing')
            assert all(e in record['evidence'] for e in claims), cid


def assert_assay_extract_assignments(record):
    measured = [m for m in record['measurements'] if m['condition_id'] in SAMPLES]
    assert len(measured) == 43
    for measurement in measured:
        mid = measurement['measurement_id']
        route = BUFFER if mid.endswith(('-cat', '-sod')) else ACETONE
        assert _contains(measurement['sampling_context'], route), (mid, 'wrong or missing extract')
        claims = _evidence(measurement['quantity']['evidence'], route)
        assert claims, (mid, 'extract assignment lacks p. 808 evidence')
        assert all(e in record['evidence'] for e in claims), mid
    # GR belongs with the acidified-acetone route, including the conflicting 7.04 prose result.
    gr = [m for m in measured if m['measurement_id'].endswith(('-gr', '-gr-conflicting-prose'))]
    assert len(gr) == 6
    assert any(m['quantity']['reported_value'] == '7.04' for m in gr)
    for measurement in gr:
        assert _contains(measurement['sampling_context'], ACETONE), measurement['measurement_id']
        assert not _contains(measurement['sampling_context'], BUFFER), measurement['measurement_id']


def assert_analytical_and_culture_contexts_separate(record):
    conditions = {c['condition_id']: c for c in record['conditions']}
    for cid in (*SAMPLES, COHORT):
        assert not conditions[cid].get('volumes'), (cid, 'analytical quantity became culture volume')
    # The study-level regressions span unlike assay extracts and cannot inherit one preparation.
    context = conditions[COHORT]
    texts = [context['description'], *(e['claim'] for e in context['evidence'])]
    texts += [m['sampling_context'] for m in record['measurements'] if m['condition_id'] == COHORT]
    assert all(not _contains(text, ACETONE) and not _contains(text, BUFFER) for text in texts)
    greenhouse = _normalize(conditions['vm31c-biochemical-greenhouse']['description'])
    assert 'greenhouse leaf age' in greenhouse and 'not established' in greenhouse


def test_all_five_samples_retain_both_reported_preparations():
    assert_two_sample_preparations(json.loads(RECORD.read_text()))


def test_all_assay_results_retain_the_correct_extract_including_gr_variant():
    assert_assay_extract_assignments(json.loads(RECORD.read_text()))


def test_assay_preparation_does_not_create_culture_volumes_or_one_pooled_extract():
    assert_analytical_and_culture_contexts_separate(json.loads(RECORD.read_text()))

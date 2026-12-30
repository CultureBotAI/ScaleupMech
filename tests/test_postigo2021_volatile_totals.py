"""Postigo2021 §2.3.2, Table S1 and Table 6 source contracts (issue164).

https://doi.org/10.3390/fermentation7040290
Empirical volatile totals have no documented aggregation formula. Their source
uncertainties are not interchangeable between tables. Qt is a separate assay.
"""
import json
from pathlib import Path

import pytest

RECORDS = Path(__file__).resolve().parents[1] / 'data' / 'scale_transfers'
# S1 row order: higher alcohols, esters, acids, aldehydes/cetones.
S1 = {
    'cli70': ('84.50 ± 3.61', '1.77 ± 0.33', '15.08 ± 1.60', '1.69 ± 0.19'),
    'cli275': ('98.72 ± 2.92', '1.19 ± 0.07', '18.21 ± 0.65', None),
    'cli1056': ('132.21 ± 6.34', '0.82 ± 0.04', '14.38 ± 0.35', None),
    'cli1109': ('129.41 ± 4.22', '2.74 ± 0.40', '18.28 ± 2.71', None),
    'g354': ('94.75 ± 1.73', '1.27 ± 0.12', '14.74 ± 0.18', None),
    'g520': ('177.29 ± 4.60', '3.06 ± 0.09', '22.33 ± 2.80', None),
    's04': ('139.08 ± 12.41', '2.89 ± 0.43', '17.05 ± 1.03', '0.67 ± 0.43'),
    'g4': ('36.93 ± 4.37', '0.74 ± 0.25', '6.25 ± 0.36', '0.55 ± 0.11'),
}
SUFFIXES = ('total-higher-alcohols', 'total-esters', 'total-acids', 'total-aldehydes-cetones')
EXCEPTIONS = {
    ('g520', 0): 'g520-table6-lab-total-higher-alcohols',
    ('g520', 1): 'g520-table6-lab-total-esters',
    ('g520', 2): 'g520-tables1-lab-total-acids',
    ('s04', 0): 's04-table6-lab-total-higher-alcohols',
    ('s04', 1): 's04-s1-lab-total-esters',
    ('s04', 2): 's04-table6-lab-total-fatty-acids',
    ('s04', 3): 's04-s1-lab-total-aldehydes-cetones',
}
T6 = {
    'g520': [('177.29 ± 4.60', '3.06 ± 0.09', '22.33 ± 1.49'),
             ('91.11 ± 5.21', '0.76 ± 0.12', '13.00 ± 0.18')],
    's04': [('139.08 ± 12.41', '2.89 ± 0.11', '17.05 ± 1.03'),
            ('80.41 ± 5.20', '1.12 ± 0.10', '17.01 ± 0.66')],
}


def citations(node):
    if isinstance(node, dict):
        if 'claim' in node and 'reference' in node:
            yield node
        for value in node.values():
            yield from citations(value)
    elif isinstance(node, list):
        for value in node:
            yield from citations(value)


def check_s1(record, strain):
    measurements = {m['measurement_id']: m for m in record['measurements']}
    for i, literal in enumerate(S1[strain]):
        if literal is None:
            assert not any('total-aldehydes' in mid for mid in measurements)
            assert any('Total aldehydes/cetones' in e['claim'] and 'nd' in e['claim']
                       and 'not detected' in e['claim']
                       and e['reference'].endswith('/s1') and 'S1' in e['locator']
                       for e in citations(record))
            continue
        mid = EXCEPTIONS.get((strain, i), strain + '-lab-' + SUFFIXES[i])
        m = measurements[mid]
        assert m['evidence_level'] == 'OBSERVED', mid
        assert m['condition_id'] == strain + '-lab-1l'
        assert m['quantity']['reported_value'] == literal
        assert m['quantity']['qualifier'] == 'REPORTED'
        assert m['quantity']['unit'] == 'mg L−1'
        assert any(e['reference'].endswith('/s1') and 'S1' in e['locator']
                   for e in m['quantity']['evidence'])


def check_derivation(record, strain):
    if strain in ('g520', 's04'):
        return  # These unchanged control records have their own scoped provenance.
    assert any(g['scope'] == 'measurement_basis' and g.get('condition_id') == strain + '-lab-1l'
               and 'class totals' in g['reason'] and 'unresolved' in g['reason']
               for g in record['research_gaps'])
    assert any('class totals' in text and 'unresolved' in text for text in record['limitations'])
    assert any('class totals' in e['claim'] and '§2.3.2' in e['locator']
               and e['reference'] == 'https://doi.org/10.3390/fermentation7040290'
               for e in record['evidence'])
    assert all('source_license' not in e for e in citations(record) if e['reference'].endswith('/s1'))
    for name in ('Qt', 'Apparent attenuation'):
        selected = [m for m in record['measurements'] if m['name'] == name]
        assert len(selected) == 1 and selected[0]['evidence_level'] == 'REPORTED_CALCULATION'


def check_table6(record, strain):
    if strain not in T6:
        return
    measurements = {m['measurement_id']: m for m in record['measurements']}
    for phase, literals in zip(('lab', 'brewery'), T6[strain], strict=True):
        for suffix, literal in zip(('higher-alcohols', 'esters', 'fatty-acids'), literals, strict=True):
            m = measurements[f'{strain}-table6-{phase}-total-{suffix}']
            assert m['evidence_level'] == 'OBSERVED'
            assert m['quantity']['reported_value'] == literal
            assert m['quantity']['unit'] == 'mg L−1'
            assert any('Table6' in ''.join(e['locator'].split()) for e in m['quantity']['evidence'])


@pytest.mark.parametrize('strain', S1)
def test_volatile_class_totals_preserve_empirical_source_scope(strain):
    paths = list(RECORDS.glob(f'saccharomyces-cerevisiae-{strain}-postigo2021-*.yaml'))
    assert len(paths) == 1
    record = json.loads(paths[0].read_text())
    check_s1(record, strain)
    check_derivation(record, strain)
    check_table6(record, strain)

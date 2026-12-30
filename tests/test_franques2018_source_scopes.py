"""Source contracts for issues106/108: Franquès2018 Tables2/4 and Methods6.

Primary: https://doi.org/10.20870/oeno-one.2018.52.1.1908
The two strain records describe the same mixed wines, not replicate experiments.
"""
import json
from pathlib import Path

import pytest

RECORDS = Path(__file__).resolve().parents[1] / 'data' / 'scale_transfers'
HTML = 'https://oeno-one.eu/article/view/1908'


@pytest.fixture(params=['1pw13', '2pw22'])
def record(request):
    path = RECORDS / f'oenococcus-oeni-{request.param}-franques2018-cohort-winery-scale-context.yaml'
    return json.loads(path.read_text())


def citations(node):
    if isinstance(node, dict):
        if 'reference' in node and 'locator' in node:
            yield node
        for value in node.values():
            yield from citations(value)
    elif isinstance(node, list):
        for value in node:
            yield from citations(value)


def test_carignan_concentration_bounds_do_not_become_a_difference(record):
    measurements = {m['measurement_id']: m for m in record['measurements']}
    comparisons = {c['comparison_id']: c for c in record['comparisons']}
    concentration = comparisons['carignan-ww-co-malic-acid']
    assert concentration['comparability'] == 'NOT_ESTABLISHED'
    assert set(concentration['measurement_ids']) == {'ww-carignan-malic-acid', 'co-carignan-malic-acid'}
    for mid in concentration['measurement_ids']:
        quantity = measurements[mid]['quantity']
        assert (quantity['reported_value'], quantity['unit'], quantity['qualifier']) == ('< 0.1', 'g/L', 'LESS_THAN')
    timing = comparisons['carignan-ww-co-timing']
    assert timing['comparability'] == 'SOURCE_REPORTED_DIFFERENT'
    assert timing['measurement_ids'] == ['co-carignan-relative-completion']
    assert measurements['co-carignan-relative-completion']['reference_condition_id'] == 'ww-carignan'


def test_barrel_fill_is_scoped_to_the_ww_wines(record):
    conditions = {c['condition_id']: c for c in record['conditions']}
    for variety in ['grenache', 'carignan']:
        ww = conditions['ww-' + variety]['volumes']
        assert len(ww) == 1
        assert ww[0]['kind'] == 'INITIAL_MEDIUM_VOLUME'
        assert (ww[0]['quantity']['reported_value'], ww[0]['quantity']['unit']) == ('225', 'L')
        assert not conditions['co-' + variety].get('volumes')
        assert any(gap['scope'] == 'volumes' and gap.get('condition_id') == 'co-' + variety
                   for gap in record['research_gaps'])


def test_html_citations_do_not_inherit_the_deposit_pdf_license(record):
    all_citations = list(citations(record))
    html_citations = [item for item in all_citations if item['reference'] == HTML]
    assert len(html_citations) == 13
    assert all('source_license' not in item for item in html_citations)
    assert all('Publisher HTML Table 3' in item['locator'] for item in html_citations)
    pdf_citations = [item for item in all_citations if item['reference'].startswith('https://doi.org/')]
    assert pdf_citations
    assert all('https://hdl.handle.net/20.500.11797/imarina6362980' in item.get('source_license', '')
               for item in pdf_citations)


def test_table2_literals_units_and_limits_remain_source_reported(record):
    measurements = {m['measurement_id']: m['quantity'] for m in record['measurements']}
    columns = ['ww-grenache', 'co-grenache', 'ww-carignan', 'co-carignan']
    # Printed Table2 column order, including uncertainty spacing and bounds.
    final_rows = {
        'residual-sugars': ('g/L', ['0.16', '0.23', '0.13', '0.21']),
        'glycerol': ('g/L', ['6.80', '6.80', '8.66', '8.43']),
        'ph': ('pH', ['3.32', '3.32', '3.34', '3.33']),
        'tartaric-acid': ('g/L', ['2.41', '2.49', '2.51', '2.47']),
        'total-acidity': ('g/L', ['5.7±0.2', '5.9±0.2', '6.5±0.2', '6.5±0.2']),
        'volatile-acidity': ('g/L', ['0.45±0.07', '0.41±0.08', '0.55±0.09', '0.54± 0.08']),
        'lactic-acid': ('g/L', ['0.41', '0.21', '0.72', '0.7']),
        'malic-acid': ('g/L', ['< 0.1', '0.4', '< 0.1', '< 0.1']),
        'citric-acid': ('g/L', ['< 0.05', '< 0.05', '< 0.05', '< 0.05']),
        'alpha-amino-nitrogen': ('mg/L', ['13.2', '55.9', '47.7', '48.2']),
        'ammoniacal-nitrogen': ('mg/L', ['7.8', '7.9', '5.9', '6.5']),
        'folin-ciocalteu': ('index (unit not reported)', ['62.96', '67.71', '55.32', '53.89']),
        'anthocyanins': ('mg/L', ['466', '484', '555', '546']),
        'tannins': ('g/L', ['3.71', '3.76', '2.53', '2.50']),
    }
    checked = 0
    for endpoint, (unit, values) in final_rows.items():
        for condition, value in zip(columns, values, strict=True):
            quantity = measurements[condition + '-' + endpoint]
            assert quantity['reported_value'] == value
            assert quantity['unit'] == unit
            assert quantity['qualifier'] == ('LESS_THAN' if value.startswith('<') else 'REPORTED')
            checked += 1
    missing_unit = 'unit not reported in initial Table 2 block'
    initial_rows = {
        'sugars': (missing_unit, ['0.25', '0.45']),
        'ph': ('pH', ['3.20', '3.18']),
        'ethanol': (missing_unit, ['14.95±0.11', '13.95±0.10']),
        'acetic-acid': (missing_unit, ['0.31', '0.44']),
        'malic-acid': ('g/L', ['0.4', '1.0']),
    }
    for endpoint, (unit, values) in initial_rows.items():
        for variety, value in zip(['grenache', 'carignan'], values, strict=True):
            quantity = measurements['af-' + variety + '-' + endpoint]
            assert (quantity['reported_value'], quantity['unit'], quantity['qualifier']) == (value, unit, 'REPORTED')
            checked += 1
    assert checked == 66

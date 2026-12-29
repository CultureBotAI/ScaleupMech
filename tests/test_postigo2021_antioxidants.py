"""Postigo §2.3.4 and Table5: calibrated quantities are distinct from raw responses."""
import json
from pathlib import Path
import pytest

RECORDS=Path(__file__).resolve().parents[1]/'data/scale_transfers'
# Printed means, SDs and within-column groups, not reconstructed quantities.
TABLE5={
 'cli70':(('3.84 ± 0.26','cde'),('8.53 ± 0.37','a')),
 'cli275':(('4.67 ± 0.59','ab'),('8.80 ± 0.04','a')),
 'cli1056':(('4.31 ± 0.26','abc'),('8.88 ± 0.47','a')),
 'cli1109':(('4.07 ± 0.20','abcd'),('8.19 ± 0.44','a')),
 'g354':(('3.89 ± 0.25','abcd'),('9.14 ± 0.37','a')),
 'g520':(('4.74 ± 0.20','a'),('8.68 ± 0.03','a')),
 's04':(('3.78 ± 0.00','cde'),('8.37 ± 0.21','a')),
 'g4':(('2.99 ± 0.20','e'),('6.21 ± 0.37','b')),
}

def check_components(record,strain):
    for name,(literal,group) in zip(('Q1','Q2'),TABLE5[strain],strict=True):
        selected=[m for m in record['measurements'] if m['name']==name or m['name'].startswith(name+' ')]
        assert len(selected)==1
        m=selected[0];q=m['quantity']
        assert m['condition_id']==strain+'-lab-1l'
        assert m['evidence_level']=='REPORTED_CALCULATION'
        assert (q['reported_value'],q['unit'],q['qualifier'])==(literal,'mmol TE L−1','REPORTED')
        assert any(text in q['basis'] for text in ('group '+group+'.','Source superscript: '+group+'.'))
        assert any('Table5' in ''.join(e['locator'].split()) for e in q['evidence'])
        assert any('Trolox' in e['claim'] and 'calibration' in e['claim'] and '§2.3.4' in e['locator'] for e in q['evidence'])
        if strain not in ('g520','s04'):
            assert 'calibrated Table 5 value' in m['sampling_context'] and 'µC' in m['sampling_context']
    qt=[m for m in record['measurements'] if m['measurement_id'].endswith('-qt')]
    assert qt and all(m['evidence_level']=='REPORTED_CALCULATION' for m in qt)
    if strain=='g4':
        assert qt[0]['quantity']['reported_value']=='9.20 ± 0.57'
        assert '9.50' in qt[0]['quantity']['basis'] and 'unresolved' in qt[0]['quantity']['basis']

@pytest.mark.parametrize('strain',TABLE5)
def test_table5_components_use_one_calibrated_value_convention(strain):
    paths=list(RECORDS.glob(f'saccharomyces-cerevisiae-{strain}-postigo2021-*.yaml'));assert len(paths)==1
    check_components(json.loads(paths[0].read_text()),strain)

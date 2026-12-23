"""Audit cohort membership and compute paired changes from the Excel notebook outputs.
Run with Python 3 in the extracted supplement, or pass the notebook results ZIP as argv[1].
No programming packages or network access are required. Outputs are written to the working directory.
"""
from pathlib import Path
from zipfile import ZipFile
import csv,io,sys,itertools
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('Results')
z=ZipFile(src) if src.is_file() else None
def table(n):
    raw=z.read(n) if z else (src/n).read_bytes()
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
def save(n,rows):
    with open(n+'.csv','w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
def member(row):return tuple(row['cohort_ids'].split(' | '))
groups={'New Orleans':{'LSU2023','LSU2021_ALT','LSU2025_ALT','LSU_DISJOINT'},
        'Chicago':{'UIC_AIRWAY_ALT','GAS2026','UIC_PERCENT'},
        'Adelaide':{'HAN2020','ADE_LOW','ADE_HIGH'},
        'Cologne':{'ZIRK2021'},'Helsinki':{'GRONHOLM2013'},'Athens 2009-10':{'IGOUMENAKIS2014'},
        'Later Athens':{'KAT2024'}}
# LSU_DISJOINT combines two disjoint recruitment periods. It may never coincide with Mire.
# Adelaide, Chicago and other alternatives include hypothetical replacements, not new studies.
known=set('MI2023 AU2022 BONN2026 KATOUMAS2019 POESCHL2010 SRIROMPOTONG2003 BAKATHIR2009 DE2026 FLYNN2006 FR2020 JUNDT2012 MUSA_GA RS_CONDITIONAL THAI_ADULTS VILNIUS WANG_ALL WANG_INDEX high_events low_events rounding_13_219 rounding_13_220 rounding_13_218'.split()).union(*groups.values())
checks=[]
for name in sorted(z.namelist() if z else [p.name for p in src.glob('*.csv')]):
    if not name.endswith('.csv'):continue
    for j,r in enumerate(table(name),1):
        if 'cohort_ids' not in r:continue
        ids=member(r)
        allowable=known | ({'ADITYA_ABSTRACT_ONLY'} if name in ('reviewer_unretrieved_sensitivity.csv','reassessment_scenarios.csv') else set())
        assert len(ids)==len(set(ids)) and set(ids)<=allowable,ids
        seen={g:' + '.join(sorted(set(ids)&v)) for g,v in groups.items()}
        assert not any(' + ' in v for v in seen.values()),(name,ids)
        checks.append(dict(file=name,row=j,cohorts=' | '.join(sorted(ids)),**seen))
save('Model_membership',checks)
fits={frozenset(member(r)):r for r in table('extended_omissions.csv')}
full=frozenset(member(next(r for r in table('model_estimates.csv') if r['scenario']=='primary')))
variable={'GRONHOLM2013':'Helsinki','HAN2020':'Adelaide','IGOUMENAKIS2014':'Athens 2009–10','ZIRK2021':'Cologne','KAT2024':'Athens 2020–21'}
assert len(fits)==32 and len(full)==12 and set(variable)<=full
pairs=[];ranges=[]
for k,label in variable.items():
    diffs=[]
    for ids,a in fits.items():
        if k not in ids:continue
        b=fits[ids-{k}]
        delta=100*(float(a['risk'])-float(b['risk']))
        diffs.append(delta)
        pairs.append(dict(cohort=label,other_cohorts=' | '.join(sorted(ids-{k})),with_risk_pct=100*float(a['risk']),without_risk_pct=100*float(b['risk']),difference_pp=delta))
    assert len(diffs)==16
    ranges.append(dict(cohort=label,pairs=16,minimum_pp=min(diffs),maximum_pp=max(diffs),positive=sum(x>0 for x in diffs),full_minus_omission_pp=100*(float(fits[full]['risk'])-float(fits[full-{k}]['risk']))))
save('Paired_comparisons',pairs)
save('Influence_ranges',ranges)
print(len(checks),'result rows',len(set(x['cohorts'] for x in checks)),'distinct identifier combinations',len(pairs),'paired contrasts')
for r in ranges:print(r['cohort'],round(r['minimum_pp'],4),round(r['maximum_pp'],4),r['positive'],round(r['full_minus_omission_pp'],4))



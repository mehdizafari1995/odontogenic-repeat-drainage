"""Run in Python with ESM_2.zip or the complete submission ZIP and the ZIP exported by its notebook as arguments.
Requires numpy, scipy, python-docx and pypdfium2. This audit checks calculations, not source validity.
"""
from pathlib import Path
from zipfile import ZipFile
import sys, re, csv, io, hashlib, json
import numpy as np
from scipy.special import expit
from scipy.stats import binom, norm, beta
from scipy.integrate import quad_vec
from docx import Document
import pypdfium2 as pdf
if not __debug__: raise RuntimeError("Run without -O")
z=ZipFile(sys.argv[1]);m=ZipFile(io.BytesIO(z.read('ESM_2.zip'))) if 'ESM_2.zip' in z.namelist() else z;a=ZipFile(sys.argv[2])
def rows(k):return list(csv.DictReader(io.StringIO(m.read(k).decode('utf-8-sig'))))
def result(n):return rows('Results/'+n+'.csv')
def normalized(b):
 ids={}
 def change(match):return ids.setdefault(match.group(),str(len(ids)).encode())
 return re.sub(rb'(?<=[#"])(?:[mpI]|image)[a-f0-9]{10}(?=["\)])',change,re.sub(rb'<dc:date>.*?</dc:date>',b'',b))
assert len(a.namelist())==65
assert set(a.namelist())==set(json.loads(m.read('Results/manifest.json'))['files']) | {'manifest.json'}
assert len(rows('MANIFEST.csv'))==len(m.namelist())-1
for row in rows('MANIFEST.csv'):
 assert hashlib.sha256(m.read(row['path'])).hexdigest()==row['sha256'],row['path']
for k in a.namelist():
 if k=='manifest.json':continue
 x=a.read(k);y=m.read(('Figures/' if k.startswith('Fig') else 'Results/')+k)
 if k.endswith('.pdf'):
  assert re.sub(rb'/CreationDate \(D:[^)]+\)',b'',x)==re.sub(rb'/CreationDate \(D:[^)]+\)',b'',y),k
  assert pdf.PdfDocument(x)[0].render(scale=2).to_pil().tobytes()==pdf.PdfDocument(y)[0].render(scale=2).to_pil().tobytes()
 elif k.endswith('.svg'):assert normalized(x)==normalized(y),k
 else:assert x==y,k
for f in [a,m]:
 h=json.loads(f.read('manifest.json' if f==a else 'Results/manifest.json'))
 for k,v in h['files'].items():
  assert hashlib.sha256(f.read(('' if f==a else 'Figures/' if k.startswith('Fig') else 'Results/')+k)).hexdigest()==v
print('Exports match after PDF date and SVG date/ID normalization. Both manifests verified.')
flow=rows('Reassessment/Flow.csv')
for s in set(r['stage'] for r in flow):
 g=[r for r in flow if r['stage']==s];assert {int(r['stage_total']) for r in g}=={sum(int(r['count']) for r in g)}
C={r['id']:r for r in rows('Reassessment/Cohorts.csv')}
P={i for i,r in C.items() if r['reference']=='True'}
assert len(P)==12 and {i for i in P if C[i]['strict']=='True'}=={'HAN2020'}
assert [sum(int(C[i][k]) for i in P) for k in ['events','n']]==[120,1929]
for r in result('study_estimates'):
 if r['cohort'] in P:
  x,n=int(r['events']),int(r['n'])
  assert (x,n)==tuple(int(C[r['cohort']][k]) for k in ('events','n'))
  assert np.allclose([float(r[k]) for k in ['risk','low','high']],[x/n,beta.ppf(.025,x,n-x+1),beta.ppf(.975,x+1,n-x)],rtol=0,atol=1e-8)
print('Figs 1 and 2: flow subtotals, 12 cohorts and exact intervals checked.')
V=rows('Verification/numerical_verification.csv')
M={r['scenario']:r for r in result('model_estimates')};T=result('table3');L=result('leave_one_out')
assert len(T)==19 and len(V)==38 and len(L)==12
err=[]
for j,r in enumerate(V):
 b=T[j] if j<19 else result('reviewer_family_sensitivity')[0] if j==19 else result('reviewer_unretrieved_sensitivity')[0] if j==20 else M[r['scenario']] if j<26 else next(y for y in L if y['omitted']==r['scenario'][5:])
 for k in ['risk','low','high','k','events','n']:
  u,v=float(r[k]),float(b[k]);err.append(abs(u-v));assert round(u*100,2)==round(v*100,2),(j,k)
assert set(r['omitted'] for r in L)==P
for r in L:assert set(r['cohort_ids'].split(' | '))==P-{r['omitted']}
families=[set(v['cohort_ids'].split(' | ')) for v in V if v['scenario'].startswith('family_') or v['scenario']=='broader']
assert len(families)==6 and len(set.intersection(*families))==16 and all(len(x)==18 for x in families)
if 'Manuscript.docx' in z.namelist():
 d=Document(io.BytesIO(z.read('Manuscript.docx')))
 assert len(d.tables[2].rows)==20
 for r,x in zip(T,d.tables[2].rows[1:]):
  assert [c.text for c in x.cells]==[r['label'],r['k'],r['events']+'/'+format(int(r['n']),','),'%.2f (%.2f–%.2f)'%tuple(100*float(r[k]) for k in ['risk','low','high'])]
 print('Word Table 3: 19 rows matched.')
else:print('Word comparison skipped in standalone supplement mode.')
print('Figs 3, 4 and S2: 38 fits including six report selections and 12 omissions. Max absolute error',max(err))
for key in ['risk','low','high','pi_low','pi_high']:
 assert round(float(V[0][key])*100,2)==round(float(M['primary'][key])*100,2)
for k in ['risk','low','high']:assert round(float(result('method_crosscheck')[0][k])*100,2)==round(float(rows('Verification/reml_verification.csv')[0][k])*100,2)
R=result('appraisal_reassessment')
assert len(R)==216 and len(set((r['study_id'],r['domain']) for r in R))==216 and len(set(r['domain'] for r in R))==8
assert set(r['study_id'] for r in R)=={k for k,v in C.items() if v['inventory']=='True'}
print('S1: complete 27 by 8 appraisal grid.')
for model in ('primary','broader'):
 r=M[model];prob,err=quad_vec(lambda u:norm.pdf(u)*binom.pmf(np.arange(101),100,expit(float(r['beta'])+u*float(r['tau']))),-11,11,epsabs=1e-12)
 submitted=[float(v['probability']) for v in result('count_probabilities') if v['model']==model]
 print('S3',model,'2.5/50/97.5 percentiles',np.searchsorted(prob.cumsum(),[.025,.5,.975]),'max difference',max(abs(prob-submitted)))
 assert np.allclose(prob,submitted,rtol=0,atol=1e-6)
for r in result('within_report'):
 x,n,b=[int(r[k]) for k in ['patients','initial','alternative']]
 y=100*x/n;alt=100*b/n if r['unit']=='procedures' else 100*x/b
 assert np.allclose([y,alt,alt-y],[float(r[k]) for k in ['reference_per100','alternative_per100','delta_per100']])
print('S4: all within-report contrasts checked.')


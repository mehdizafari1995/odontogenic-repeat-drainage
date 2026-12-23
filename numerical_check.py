"""Independent numerical implementation. Run in the extracted supplement or next to the workbook.
Fixed Gauss-Legendre integration of the normal density on [-10,10], independent of
the notebook's adaptive Gauss-Hermite implementation. This verifies calculations,
not the source reports, eligibility judgments or independence of participants.
"""
import os,csv
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from openpyxl import load_workbook
import numpy as np
from scipy.special import roots_legendre,expit,logit
from scipy.optimize import minimize,minimize_scalar,brentq
from scipy.stats import chi2,t
def rows(n):
 r=iter(w[n].values); h=next(r)
 return [dict(zip(h,v)) for v in r]
w=load_workbook('Repeat_drainage_inputs.xlsx',read_only=True)
counts={r['id']:(r['events'],r['n']) for r in rows('Cohorts')}
counts['ADITYA_ABSTRACT_ONLY']=(75,259)
plans={r['scenario']:set(r['cohort_ids'].split(' | ')) for r in rows('Scenarios')}
P=plans['primary']
assert P=={r['id'] for r in rows('Endpoint audit') if r['classification'] in ('Definite','Probable')}
assert plans['broader']==P|set('FR2020 DE2026 LSU2023 GAS2026 FLYNN2006 JUNDT2012 BAKATHIR2009'.split())
assert plans['omit_overlap']==P-set('ZIRK2021 IGOUMENAKIS2014 HAN2020 GRONHOLM2013'.split())
G={(r['study_id'],r['domain']):r['provisional_judgment'] for r in rows('Appraisal')}
domains=list(dict.fromkeys(d for i,d in G))
proc={r['id'] for r in rows('Procedure audit') if r['drainage_described']==1}|{'HAN2020'}
ev={i for i in P if all(G[i,d]=='Lower concern' for d in domains[2:4])}
plans.update(event_check=ev,sample_check={i for i in ev if G[i,domains[0]]!='Concern'},drainage=proc,drainage_no_thai=proc-{'SRIROMPOTONG2003'},drainage_plus=proc|{'DE2026'},omit_two=P-{'GRONHOLM2013','KAT2024'},one_period=P-{'KAT2024'},conditional=P|{'ADITYA_ABSTRACT_ONLY'})
old=set(P)
P=old|{'LSU2021_ALT','MI2023'}
for key in ['primary','omit_overlap','omit_han','omit_thai','add_kaercher','add_salmon','add_jundt','add_bakathir','add_four']:
 plans[key]|={'LSU2021_ALT','MI2023'}
for key in ['broader']+['family_'+str(i) for i in range(1,7)]:
 plans[key].add('MI2023')
plans.update(prior10=old,plus_lsu=old|{'LSU2021_ALT'},plus_mi=old|{'MI2023'},omit_two=P-{'GRONHOLM2013','KAT2024'},one_period=P-{'KAT2024'},conditional=P|{'ADITYA_ABSTRACT_ONLY'})
for key in ['drainage','drainage_no_thai','drainage_plus']:
 plans[key].add('MI2023')
x,a=roots_legendre(2048);x*=10
logw=np.log(a*10)-.5*x*x-.5*np.log(2*np.pi)
def fit(ids):
 y,n=np.array([counts[i] for i in sorted(ids)],float).T
 def objective(v):
  u=v[0]+v[1]*x
  l=y[:,None]*u-n[:,None]*np.logaddexp(0,u)+logw
  m=l.max(1)
  return -np.sum(m+np.log(np.exp(l-m[:,None]).sum(1)))
 b0=logit(y.sum()/n.sum())
 # Profile the scale, explicitly including the boundary at zero.
 def profile(b,ret=False):
  f=lambda s:objective((b,s))
  res=minimize_scalar(f,bounds=(0,3.5),method='bounded',options={'xatol':1e-9})
  pair=min((f(0),0),(res.fun,res.x))
  return pair if ret else pair[0]
 b=minimize_scalar(profile,bounds=(b0-2,b0+2),method='bounded',options={'xatol':1e-10}).x
 best,tau=profile(b,True)
 if tau==0:b=b0
 boundary=lambda v:profile(v)-best-chi2.ppf(.95,1)/2
 lo,hi=[brentq(boundary,b,b+side) for side in (-3,3)]
 h=.0005
 se=h/np.sqrt(profile(b+h)+profile(b-h)-2*best)
 radius=t.ppf(.975,len(ids)-2)*np.hypot(se,tau)
 return [len(ids),int(y.sum()),int(n.sum()),*expit([b,lo,hi,b-radius,b+radius]),tau]
keys='primary prior10 plus_lsu plus_mi omit_overlap omit_han omit_thai add_kaercher add_salmon add_jundt add_bakathir add_four broader event_check sample_check drainage drainage_no_thai drainage_plus omit_two one_period conditional'.split()
keys+=['family_'+str(i) for i in range(2,7)]
for k in sorted(P):
 plans['drop_'+k]=P-{k};keys.append('drop_'+k)
with open('numerical_verification.csv','w',newline='',encoding='utf8') as file:
 wr=csv.writer(file);wr.writerow('scenario k events n risk low high pi_low pi_high tau cohort_ids'.split())
 for k in keys:
  v=fit(plans[k]);wr.writerow([k,*v,' | '.join(sorted(plans[k]))]);print(k,*v[:3],*[round(i*100,3) for i in v[3:8]],flush=True)




# Independent restricted likelihood score equation and modified Hartung-Knapp check.
y,n=np.array([counts[i] for i in sorted(P)],float).T
effect=logit(y/n)
variance=n/(y*(n-y))
def score(v):
 weights=1/(v+variance)
 resid=effect-weights@effect/weights.sum()
 return sum((weights*resid)**2)-sum(weights)+sum(weights**2)/sum(weights)
tau2=brentq(score,0,100) if score(0)>0 else 0.
weights=1/(tau2+variance)
avg=weights@effect/weights.sum()
q=sum(weights*(effect-avg)**2)
radius=t.ppf(.975,len(P)-1)*np.sqrt(max(1,q/(len(P)-1))/weights.sum())
with open('reml_verification.csv','w',newline='',encoding='utf8') as file:
 wr=csv.writer(file);wr.writerow(['risk','low','high','tau_squared']);wr.writerow([*expit([avg,avg-radius,avg+radius]),tau2])
print('REML',expit([avg,avg-radius,avg+radius]))


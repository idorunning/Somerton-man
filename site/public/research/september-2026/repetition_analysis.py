"""Somerton retained-line repetition test. Python + numpy; seed 19481201.
Null: uniformly permute existing letter tokens into fixed-length lines.
Primary statistic: number of unordered identical-letter pairs within lines.
Secondary motifs are exploratory; no claim to compare routes with prose.
"""
from collections import Counter
from math import comb
from itertools import product
from pathlib import Path
import json
import numpy as np
BASE=['WRGOABABD','WTBIMPANETP','MLIABOAIAQC','ITTMTSAMSTGAB']
N=200000
rng=np.random.default_rng(19481201)
# Shared random permutations of 44 distinct token positions, all variants.
perms=np.argsort(rng.random((N,44)),axis=1).astype(np.int8)
cuts=[0,9,20,31,44]
out=[]
for a,b,c,d in product('WM','WM','CS','GC'):
 lines=[a+BASE[0][1:],b+BASE[1][1:],BASE[2][:-1]+c,BASE[3][:-3]+d+'AB']
 s=''.join(lines); vals=np.array([ord(ch)-65 for ch in s],dtype=np.int8); sh=vals[perms]
 observed=sum(comb(v,2) for x in lines for v in Counter(x).values())
 sim=np.zeros(N,dtype=np.int16)
 for st,en in zip(cuts,cuts[1:]):
  for i in range(st,en):
   sim+=(sh[:,i+1:en]==sh[:,i,None]).sum(axis=1).astype(np.int16)
 total=sum(comb(v,2) for v in Counter(s).values());expected=total*224/946
 out.append(dict(variant=a+b+c+d,lines=lines,observed=observed,expected=expected,p_upper=(int((sim>=observed).sum())+1)/(N+1)))
 if a+b+c+d=='WWCG':
  baseline=out[-1];baseline['counts']=[dict(Counter(x)) for x in lines]
  baseline['null_interval_95']=np.quantile(sim,[.025,.975]).tolist()
  baseline['histogram']={str(k):int(v) for k,v in zip(*np.unique(sim,return_counts=True))}
  # ABA, ABAB exclude same-letter AAA and AAAA; line boundaries never crossed.
  motif_sims={k:np.zeros(N,dtype=np.int16) for k in ('ABA','ABAB','adjacent_equal')}
  for st,en in zip(cuts,cuts[1:]):
   z=sh[:,st:en]
   motif_sims['ABA']+=((z[:,:-2]==z[:,2:])&(z[:,:-2]!=z[:,1:-1])).sum(axis=1).astype(np.int16)
   motif_sims['ABAB']+=((z[:,:-3]==z[:,2:-1])&(z[:,1:-2]==z[:,3:])&(z[:,:-3]!=z[:,1:-2])).sum(axis=1).astype(np.int16)
   motif_sims['adjacent_equal']+=(z[:,:-1]==z[:,1:]).sum(axis=1).astype(np.int16)
  observed_motifs={
   'ABA':sum(x[i]==x[i+2] and x[i]!=x[i+1] for x in lines for i in range(len(x)-2)),
   'ABAB':sum(x[i]==x[i+2] and x[i+1]==x[i+3] and x[i]!=x[i+1] for x in lines for i in range(len(x)-3)),
   'adjacent_equal':sum(x[i]==x[i+1] for x in lines for i in range(len(x)-1))}
  baseline['motifs']={k:dict(observed=observed_motifs[k],expected=float(z.mean()),p_upper=(int((z>=observed_motifs[k]).sum())+1)/(N+1)) for k,z in motif_sims.items()}
# Exact distribution of eight As among fixed line lengths (multivariate hypergeometric).
weights=[];den=comb(44,8)
for ns in product(range(9),repeat=3):
 last=8-sum(ns)
 if last<0 or last>13:continue
 v=ns+(last,)
 if any(k>n for k,n in zip(v,[9,11,11,13])):continue
 w=1
 for k,n in zip(v,[9,11,11,13]):w*=comb(n,k)
 weights.append((v,w))
obsA=5
A=dict(counts=[2,1,3,2],same_line_pairs=obsA,expected=comb(8,2)*224/946,p_pairs_at_least_observed=sum(w for v,w in weights if sum(comb(k,2) for k in v)>=obsA)/den,p_max_at_least_three=sum(w for v,w in weights if max(v)>=3)/den)
result=dict(seed=19481201,permutations=N,baseline=baseline,variants=out,A_exact=A)
Path('analysis/results.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='variants'},indent=2))
print('Variant ranges',min(x['p_upper'] for x in out),max(x['p_upper'] for x in out))
print([(x['variant'],x['observed'],round(x['expected'],3),round(x['p_upper'],4)) for x in out])
# Exact per-letter clustering tests. These are exploratory (ten tested letters).
per_letter=[]
for ch,ct in Counter(''.join(BASE)).items():
 if ct<2:continue
 obs=[x.count(ch) for x in BASE];stat=sum(comb(x,2) for x in obs);ge=0;den=comb(44,ct)
 for abc in product(range(ct+1),repeat=3):
  n=ct-sum(abc)
  if n<0:continue
  v=abc+(n,)
  if any(a>b for a,b in zip(v,[9,11,11,13])):continue
  if sum(comb(x,2) for x in v)<stat:continue
  w=1
  for a,b in zip(v,[9,11,11,13]):w*=comb(b,a)
  ge+=w
 per_letter.append(dict(letter=ch,counts=obs,observed=stat,expected=comb(ct,2)*224/946,p_upper=ge/den))
result['per_letter_exploratory']=per_letter
Path('analysis/results.json').write_text(json.dumps(result,indent=2))

"""Recompute V16 summary statistics from deposited CSVs, not training arrays."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

root=Path(__file__).resolve().parents[1]/'results'
p=root/'V16'
a=pd.read_csv(p/'E132_arm_metrics.csv')
e=pd.read_csv(p/'E133_returns.csv')
f=pd.read_csv(p/'E134_frozen_probes.csv')
g=pd.read_csv(p/'E131_gates.csv')
assert len(a)==140 and len(g)==35 and (g.status=='passed').all()
assert len(e)==3340 and len(e.drop_duplicates(['condition','seed','trial']))==835
assert len(f)==1400
r=e.groupby(['condition','seed','arm'],as_index=False).mse.mean().rename(columns={'mse':'return_mse'})
d=a.merge(r,on=['condition','seed','arm'],how='left')
summary=d.groupby(['condition','arm'])[['full_mse','post_mse','return_mse','realized_switch_fraction']].mean().reset_index()
pd.testing.assert_frame_equal(summary,pd.read_csv(p/'arm_summary.csv'),check_exact=False,rtol=1e-10,atol=1e-12)
rows=[]
for c,group in d.groupby('condition'):
    for metric in ['full_mse','post_mse','return_mse']:
        q=group.pivot(index='seed',columns='arm',values=metric).dropna()
        for name,v in [('weight_only_minus_both',q.weight_only-q.both),('latent_only_minus_both',q.latent_only-q.both),('factorial_interaction',q.neither-q.latent_only-q.weight_only+q.both)]:
            n=len(v);nz=v[v!=0];ci=stats.t.interval(.95,n-1,loc=v.mean(),scale=stats.sem(v))
            rows.append(dict(condition=c,metric=metric,contrast=name,n=n,mean_difference=v.mean(),ci95_low=ci[0],ci95_high=ci[1],negative=int((v<0).sum()),positive=int((v>0).sum()),sign_test_p=stats.binomtest(int((nz<0).sum()),len(nz),.5).pvalue,confirmatory_primary=(c=='reference' and metric=='full_mse' and name=='weight_only_minus_both')))
contr=pd.DataFrame(rows)
pd.testing.assert_frame_equal(contr,pd.read_csv(p/'E136_seed_contrasts.csv'),check_exact=False,rtol=1e-10,atol=1e-12)
fixed=f[f.fixed_logit==0].groupby(['condition','arm']).mse.mean().rename('fixed_zero_mse')
best=f.groupby(['condition','seed','arm','context_mean']).mse.min().groupby(['condition','arm']).mean().rename('best_grid_per_context_mse')
pd.testing.assert_frame_equal(pd.concat([fixed,best],axis=1).reset_index(),pd.read_csv(p/'probe_summary.csv'),check_exact=False,rtol=1e-10,atol=1e-12)
m=pd.read_csv(root/'V15'/'E129_exact_identity.csv');errors=[]
for x in m.itertuples():
    k=np.arange(x.n+1);w=stats.binom.pmf(k,x.n,x.q);v=(1-x.eta)**k
    errors.extend([abs(.5*x.gap**2*np.dot(w,(1-v)**2)-x.bank),abs(x.q*x.gap**2*np.dot(w,v*v)-x.deployment)])
assert len(m)==450 and max(errors)<1e-10
print('Verified: 35 recorded matched groups; 140 arm rows; 835 distinct returns; 1400 probe rows; 36 seed contrasts; 450 mathematical cases.')
print(contr[contr.confirmatory_primary].to_string(index=False))
print('This checks saved tables only. Raw-array and training reproduction require the complete archive.')

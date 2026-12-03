import os,json
I,O=[os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f,=os.listdir(I)
t,v=zip(*[(x,y)for x,y in zip(*eval(open(I+'/'+f).read()).values())if y>.15]);c=len(t)//5;S=sorted
s=[S(a)[c//2]for a in zip(*[iter(v)]*c)];b,q,e=s[0],max(s),s[-1]
k=(t[-1]-t[0]>=14)*(2*(q>1.13*b)+(e>.8*q)+(s[2]<.7*e))
j=s.index(q)*c
while j>4 and S(v[j-5:j])[2]>(q*b**9)**.1:j-=1
json.dump({'label':'insufficient_data no_change spike_recovery step_stable sustained_rise'.split()[k],'onset_time':t[j]if k>1 else None},open(f'{O}/{f[:-2]}out','w'))
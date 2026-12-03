import json,os
from statistics import median as m
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=json.load(open(I+'/'+f));t,v=d['timestamps'],d['values']
w=lambda l,o:json.dump({'label':l,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
F=m(v)*.3
T=[x for x,y in zip(t,v) if y>F];V=[y for x,y in zip(t,v) if y>F];n=len(T)
if n<15 or T[-1]-T[0]<14:w('insufficient_data',None);raise SystemExit
b=m(V[:n//5]);h=b*1.15
D=next((i for i in range(n) if V[i]>h and m(V[i:i+10])>h),-1)
if D<0:w('no_change',None);raise SystemExit
for i in range(D,min(n,D+30)):
 if V[i]>b*1.35:D=i;break
P=V[D:]
if len(P)<7 or T[-1]-T[D]<14:w('insufficient_data',None);raise SystemExit
k=max(V[D:]);E=m(P[len(P)//2:]);G=m(P);o=T[D]
Q=[T[D+j] for j,y in enumerate(P) if y>b*1.35]
S=Q[-1]-Q[0] if len(Q)>1 else 0
if k>2*b and E<1.6*b and S>=5:w('spike_recovery',o)
elif E>G*1.1:w('sustained_rise',o)
elif E>b*1.08:
 while D>0 and V[D-1]>b*1.15:D-=1
 w('step_stable',T[D])
else:w('no_change',None)

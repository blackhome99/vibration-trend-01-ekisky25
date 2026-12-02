import json,os
from statistics import median as m
def s(t,v):
 M=m(v);A=[(x,y)for x,y in zip(t,v)if y>=.3*M];n=len(A)
 if n<15 or A[-1][0]-A[0][0]<14:return"insufficient_data",None
 T,V=map(list,zip(*A));q=n//4;H=V[:q];b=sorted(H)[len(H)*2//5];d=m([abs(x-b)for x in H])
 T0=max(1.15*b,b+2*d);g=next((k for k in range(8,n-7)if m(V[k:k+8])>T0),0)
 if not g:
  if sum(x>2*b for x in V[-5:])>1 and m(V[-11:-5])<1.15*b:return"insufficient_data",None
  return"no_change",None
 if g<6 or T[g-1]-T[0]<10 or n-g<7 or T[-1]-T[g]<14:return"insufficient_data",None
 P=V[g:];L=len(P);E=m(P[2*L//3:]);D=m(P[L//3:2*L//3]);K=max(P)
 Z="spike_recovery"if E<.75*K and E<1.8*b else"sustained_rise"if E>1.15*D else"step_stable"
 o=T[g+4]
 if Z[1]=="u":
  h=[i for i in range(g,n)if V[i]>max(1.2*b,b+4*d)]
  if len(h)>1:
   j=h[min(11,len(h)-1)];i=h[0];a=(V[j]-V[i])/(T[j]-T[i])
   if a>0:o=T[i]+(b-V[i])/a
 return Z,max(o,T[0])
I=os.getenv("MAKEFUN_INPUT_DIR");O=os.getenv("MAKEFUN_OUTPUT_DIR");os.makedirs(O,0,1)
for f in os.listdir(I):
 if f.endswith(".in"):
  d=json.load(open(I+"/"+f));l,o=s(d["timestamps"],d["values"]);open(O+"/"+f[:-3]+".out","w").write(json.dumps({"label":l,"onset_time":o}))

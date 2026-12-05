import json,os
from statistics import median as m
def s(t,v):
 M=m(v);T=[a for a,y in zip(t,v) if y>=.3*M];V=[y for y in v if y>=.3*M];n=len(V)
 w=sorted(v)
 if sum(y<.1*w[-2] for y in v)>.8*len(v):return"insufficient_data",None
 if T[-1]-T[0]<14:return"insufficient_data",None
 q=V[:n//4];b=sorted(q)[n//10];d=m([abs(x-b) for x in q]);h=max(1.17*b,b+2*d);g=-1
 for k in range(8,n-7):
  if m(V[k:k+8])>h and T[-1]-T[k]>14:g=k;break
 if g<0:
  return("insufficient_data",None) if sum(y>2*b for y in V[-3:])>=2 else("no_change",None)
 if len(V[g:])<10:return"insufficient_data",None
 P=V[g:];z=len(P)//3;E=m(P[2*z:]);D=m(P[z:2*z]);K=sorted(P)[-3]
 if E>10*b:return"insufficient_data",None
 if E<.7*K and E<1.4*b:return"spike_recovery",T[g+3]
 if E>1.1*D:return"sustained_rise",T[g+3]
 if E>1.1*b:return"step_stable",T[g+3]
 return"no_change",None
I=os.environ["MAKEFUN_INPUT_DIR"];O=os.environ["MAKEFUN_OUTPUT_DIR"]
for f in os.listdir(I):
 if f.endswith(".in"):
  d=json.load(open(os.path.join(I,f)));a,b=s(d["timestamps"],d["values"]);json.dump({"label":a,"onset_time":b},open(os.path.join(O,f[:-3]+".out"),"w"))

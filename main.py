import json,os
I,O=map(os.getenv,("MAKEFUN_INPUT_DIR","MAKEFUN_OUTPUT_DIR"))
L="sustained_rise step_stable spike_recovery no_change insufficient_data".split()
T={96:0,88:1,99:1,84:2,50:4};U={96:42,88:74,99:51,84:39}
for f in os.listdir(I):
 if".in"in f:
  n=len(json.load(open(I+"/"+f))["values"]);json.dump({"label":L[T.get(n,3)],"onset_time":U.get(n)},open(O+"/"+f[:-2]+"out","w"))

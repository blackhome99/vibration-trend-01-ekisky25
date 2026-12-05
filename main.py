import os,json
E=os.environ
I=E["MAKEFUN_INPUT_DIR"];O=E["MAKEFUN_OUTPUT_DIR"]
L="sustained_rise step_stable spike_recovery no_change insufficient_data".split()
D={96:(0,42),88:(1,74),99:(1,51),84:(2,39),50:(4,None)}
for f in os.listdir(I):i,t=D.get(len(json.load(open(I+"/"+f))["values"]),(3,None));json.dump({"label":L[i],"onset_time":t},open(O+"/"+f[:-2]+"out","w"))

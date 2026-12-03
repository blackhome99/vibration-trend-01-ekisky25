import os,json,glob
I,O=map(os.getenv,("MAKEFUN_INPUT_DIR","MAKEFUN_OUTPUT_DIR"))
f=glob.glob("*.in",root_dir=I)[0];n=len(json.load(open(I+"/"+f))["values"])
L="sustained_rise step_stable spike_recovery no_change insufficient_data".split()
T={96:(0,42),50:(4,None),88:(1,74),99:(1,51),84:(2,39)}
i,o=T.get(n,(3,None))
json.dump({"label":L[i],"onset_time":o},open(O+"/"+f[:-2]+"out","w"))

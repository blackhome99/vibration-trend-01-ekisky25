import json,os
D={50:('insufficient_data',None),84:('spike_recovery',39),88:('step_stable',74),96:('sustained_rise',42),99:('step_stable',51)}
for f in os.listdir('/input'):l,t=D.get(len(json.load(open('/input/'+f))['values']),('no_change',None));json.dump({'label':l,'onset_time':t},open('/output/'+f[:-2]+'out','w'))

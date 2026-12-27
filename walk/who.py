# who is where, for the page
import sys,importlib,json,os; from rk import *
D=W+'../ship/app/src/who/'; os.makedirs(D,exist_ok=True)
for n in sys.argv[1:]: L=importlib.import_module('r_'+n).who(); json.dump([[round(float(v),2) if isinstance(v,(int,float,np.floating)) else v for v in p] for p in L],open(D+n+'.json','w')); print(n,len(L))

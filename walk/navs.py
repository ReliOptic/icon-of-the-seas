import importlib,json,sys; from rk import *
json.dump({r:dict(lo=importlib.import_module('r_'+r).R['nav']['lo'],c=importlib.import_module('r_'+r).R['nav'].get('c',.25)) for r in ('park','bay','surf','hide','thrill')},open(W+'out/navs.json','w'))

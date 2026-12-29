# library of ready 3D sets. in world.py:
#   from wl import *
#   from sets import load
#   if __name__=='__main__':main({'village':load('s41','gaon')},None,samples=5)
import importlib,json,os
META=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'meta.json')))
def load(mod,name):
    """builder function of one set; the module is imported only when the set is really built"""
    def build():return importlib.import_module('sets.'+mod).SETS[name]()
    return build
def light(mod,name):
    """(mood,haze,tint,lit,shadow,wind) = the CFG line this set was designed with, for stage.py"""
    m=META[mod+'.'+name];return (m['mood'],m['hz'],tuple(m['tint']),tuple(m['lit']) if isinstance(m['lit'],list) else m['lit'],m['shs'],m['wind'])

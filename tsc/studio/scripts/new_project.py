"""python3 new_project.py NAME [folder]  -> makes folder/ (engine + sets, once) and folder/NAME/ from the starter files. default folder: ./studio"""
import sys,os,shutil
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');n=sys.argv[1];F=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else 'studio')
for d in('eng','sets','scripts'):
    if not os.path.isdir(F+'/'+d):shutil.copytree(H+'/'+d,F+'/'+d,ignore=shutil.ignore_patterns('__pycache__'))
os.makedirs(F+'/snd',exist_ok=True);P=F+'/'+n
if os.path.exists(P):sys.exit('exists: '+P)
shutil.copytree(H+'/template',P,ignore=shutil.ignore_patterns('__pycache__'));print('project',P)

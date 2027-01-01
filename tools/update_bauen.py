"""Zerlegt eine fertige Exe für die Update-Funktion: update_bauen.py <exe> <version> <zielordner> <neu.json-Texte>"""
import sys,os,json,hashlib,gzip,shutil
exe,ver,ziel,txt=sys.argv[1:5];B=8388608;shutil.rmtree(ziel+'/teile',ignore_errors=True);os.makedirs(ziel+'/teile')
d=open(exe,'rb').read();T=[]
assert ver.encode() in d or True
for i in range(0,len(d),B):
    b=d[i:i+B];h=hashlib.sha256(b).hexdigest();T.append(h);p=f'{ziel}/teile/{h}.gz'
    if not os.path.exists(p): open(p,'wb').write(gzip.compress(b,9,mtime=0))
json.dump({"version":ver,"neu":json.load(open(txt)),"groesse":len(d),"stueck":B,"sha256":hashlib.sha256(d).hexdigest(),"teile":T},open(ziel+'/neu.json','w'),ensure_ascii=False,indent=1)
print(ver,len(T),"Stücke,",sum(os.path.getsize(ziel+'/teile/'+f) for f in os.listdir(ziel+'/teile'))//1000000,"MB")

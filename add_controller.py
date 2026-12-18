#!/usr/bin/env python3
"""GLBに機能宣言(asset.extras.controller)を書き込む/取り出す小道具。メッシュは一切触らない(JSON部分だけ差し替え)。
  書き込み: python add_controller.py in.glb controller.json out.glb
  取り出し: python add_controller.py in.glb --show
"""
import json,struct,sys
def read(p):
    b=open(p,'rb').read()
    if b[:4]!=b'glTF':sys.exit('GLB(.glb)ではありません')
    jl,jt=struct.unpack('<II',b[12:20])
    if jt!=0x4E4F534A:sys.exit('先頭チャンクがJSONではありません')
    return json.loads(b[20:20+jl]),b[20+jl:]
def write(p,j,rest):
    js=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode('utf-8');js+=b' '*((4-len(js)%4)%4)
    open(p,'wb').write(b'glTF'+struct.pack('<II',2,20+len(js)+len(rest))+struct.pack('<II',len(js),0x4E4F534A)+js+rest)
a=sys.argv[1:]
if len(a)==2 and a[1]=='--show':
    j,_=read(a[0]);print(json.dumps(j.get('asset',{}).get('extras',{}).get('controller'),ensure_ascii=False,indent=2))
elif len(a)==3:
    j,rest=read(a[0]);j.setdefault('asset',{}).setdefault('extras',{})['controller']=json.load(open(a[1],encoding='utf-8'));write(a[2],j,rest);print('書き込みました:',a[2])
else:sys.exit(__doc__)

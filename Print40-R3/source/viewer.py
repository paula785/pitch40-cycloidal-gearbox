# Optional offline viewer. Generate after build.py --mesh
import json,base64,gzip,trimesh as tm,numpy as np,csv
from pathlib import Path
from gears import *
rows=list(csv.DictReader(open(root/'placement.csv')))
data=bytearray();meta={}
for name in dict.fromkeys(r['ID'] for r in rows):
    m=tm.load_mesh(root/'_mesh'/(name+'.stl'))
    assert len(m.vertices)<65536
    meta[name]=[len(data),len(m.vertices),m.faces.size]
    data+=np.array(m.vertices,dtype='<f4').tobytes()+np.array(m.faces,dtype='<u2').tobytes()
    data+=b'\0'*(-len(data)%4)
out=Path(__file__).with_name('viewer.in').read_text(encoding='utf-8-sig').replace('__METADATA__',json.dumps(meta)).replace('__ROWS__',json.dumps(rows)).replace('__BYTES__',base64.b64encode(gzip.compress(data,6)).decode())
h=stages[-1][-1]+12.5+stages[-1][-2]+101
keys={'NAME':model,'COUNT':len(rows),'RED':ratio,'RANGE':360*ratio,'LAST':len(stages)+1,'PATH':len(stages)+2,'CENTERS':[z+12+w/2 for tag,s,p,N,m,w,z in stages],'CENTER':h/2-5,'WIDE':int(h*.9+122),'SUN':'A_carrier' if model=='Core40' else 'B_sun','CLIP':-43 if model=='Core40' else -11.5,'OPTIONS':''.join(f'<option>{chr(65+i)} · {r}:1</option>' for i,r in enumerate(ratios))}
for k,v in keys.items():out=out.replace('__'+k+'__',str(v))
(root/'Viewer.html').write_text(out,encoding='utf-8')

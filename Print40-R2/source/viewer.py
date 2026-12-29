# Optional offline viewer. Generate after build.py --mesh
import json,base64,gzip,trimesh as tm,numpy as np,csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader(open(root/'placement.csv')))
data=bytearray();meta={}
for name in dict.fromkeys(r['ID'] for r in rows):
    m=tm.load_mesh(root.parent/'meshR2'/(name+'.stl'))
    assert len(m.vertices)<65536
    meta[name]=[len(data),len(m.vertices),m.faces.size]
    data+=np.array(m.vertices,dtype='<f4').tobytes()+np.array(m.faces,dtype='<u2').tobytes()
    data+=b'\0'*(-len(data)%4)
out=Path(__file__).with_name('viewer.in').read_text(encoding='utf-8-sig').replace('__METADATA__',json.dumps(meta)).replace('__ROWS__',json.dumps(rows)).replace('__BYTES__',base64.b64encode(gzip.compress(data,6)).decode())
(root/'Print40.html').write_text(out,encoding='utf-8')

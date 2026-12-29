from pathlib import Path
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
import csv, numpy as np
root=Path(__file__).resolve().parents[1]
reader=STEPControl_Reader();reader.ReadFile(str(root/'assembly'/'Pitch40.step'));reader.TransferRoots()
it=TopExp_Explorer(reader.OneShape(),TopAbs_SOLID);sh=[];bounds=[]
labels=list(csv.DictReader(open(root/'placement.csv')))
while it.More():
    s=it.Current()
    assert BRepCheck_Analyzer(s).IsValid(),len(sh)
    sh.append(s)
    b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False);bounds.append(b.Get())
    it.Next()
print('solids',len(sh),flush=True)
assert len(sh)==len(labels)
a=np.array(bounds); cand=0
bad=[]
for i,j in zip(*np.triu_indices(len(sh),1)):
    if np.any(np.minimum(a[i,3:],a[j,3:])-np.maximum(a[i,:3],a[j,:3])<1e-5):continue
    cand+=1
    common=BRepAlgoAPI_Common(sh[i],sh[j])
    assert common.IsDone()
    g=GProp_GProps();BRepGProp.VolumeProperties_s(common.Shape(),g)
    if abs(g.Mass())>1e-4:
        bad.append([i,j,labels[i]['ID'],labels[j]['ID'],g.Mass()]);print(bad[-1],flush=True)
    if cand%100==0:print(cand,flush=True)
result=f'{len(sh)} valid solids in assembly STEP. {cand} pairs with overlapping bounding boxes evaluated with OCCT. {len(bad)} common volumes above 0.0001 mm^3 at the exported phase. Nominal sizes, no fit offsets, threads, omitted hardware or external interfaces tested.\n'
print(result)
(root/'inspection'/'static.txt').write_text(result+str(bad))
assert not bad

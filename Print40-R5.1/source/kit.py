from joint import *
from collections import Counter
import csv
def fit(name,s):
    b=mesh(s);assert abs(b.bounds[0,2])<.0001
    b.export(root/'fit'/(name+'.stl'))

for d in (32.0,seat,32.16):
    fit('seat_%.2f'%d,tube(20,d/2,0,4))
for d in (15.04,shaft_fit,15.28):
    fit('shaft_%.2f'%d,tube(10.5,d/2,0,5))
for d in (mag_d+.05,mag_d+.16,mag_d+.26):
    fit('magnet_%.2f'%d,tube(6,d/2,0,2))
for h in (.6,1,1.2,1.4):
    fit('shim_%.1f'%h,tube(6,2.25,0,h))
fit('hub_pattern',bore(tube(24,7.65,0,2),pattern(4,hub_pcd/2),2.75,-1,5))
for half in [12.2,12.42,12.50]:
    fit('TPU_spider_%.2f'%half,spider(half,3))
    if half!=12.42:fit('TPU_full_%.2f'%half,spider(half))
for flip in (0,1):
    disk=tube(31,7.7,0,1.6)
    for i in range(4):
        disk=join(disk,sector(i*pi/2+flip*pi/4,10,14.5,28,1.6,3.6))
    fit('jaw_sample_'+str(flip),disk)
from shutil import copyfile
for name in ('E_tray','E_rotor','E_post','E_shim','J_anchor'):
    copyfile(root/'print'/(name+'.stl'),root/'fit'/(name+'.stl'))
rows=list(csv.DictReader(open(root/'BOM.csv')))
order=Counter()
for r in rows:
    if r['Route']=='buy' and r['ID'] not in ['J_motor_shaft','E_AS5600']:
        order[r['Specification']]+=int(r['Qty'])
write('stock.csv',[['Modelled stock only. See README for supplies and interfaces','Quantity']]+sorted(order.items()))
write('prints.csv',[['Part','Qty','Material']]+[[r['ID'],r['Qty'],'TPU 95A' if r['ID']=='J_spider' else 'PA612-CF15'] for r in rows if r['Route']=='print'])

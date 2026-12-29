from params import *
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'inspection'
for tag,n,t,z in stages:
    for j in (0,1):
        key=f'{tag}_{j+1}'
        yz=profile(n,pi*j/n,c,3600)
        d=['0','SECTION','2','HEADER','9','$ACADVER','1','AC1009','0','ENDSEC','0','SECTION','2','ENTITIES','0','POLYLINE','8','RIM','66','1','70','1']
        for p in yz:d+=['0','VERTEX','8','RIM','10',f'{p.real:.7f}','20',f'{p.imag:.7f}','30','0']
        d+=['0','SEQEND','8','RIM']
        for p,r in [(0j,23.5)]+[(p,ro+e+h) for p in pattern(6,pr)]:
            d+=['0','CIRCLE','8','BORES','10',f'{p.real:.7f}','20',f'{p.imag:.7f}','40',str(r)]
        d+=['0','ENDSEC','0','EOF']
        (root/(key+'_nominal_mm.dxf')).write_text('\n'.join(d)+'\n')
        dx=(-1)**j*e
        paths=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="230mm" viewBox="-105 -115 210 230"><rect x="-105" y="-115" width="210" height="230" fill="white"/>',
         f'<text x="-97" y="-103" fill="#153449" font-family="Arial" font-size="5" font-weight="bold">Pitch40   /   {key}    ·    View from arm toward motor</text>',
         '<g stroke-width=".22" stroke="#125869" fill="none" transform="scale(1,-1)">',
         '<polygon fill="#d9f2ef" points="'+' '.join(f'{p.real+dx:.4f},{p.imag:.4f}' for p in yz)+'"/>']
        def circle(p,r,col,fill):
            paths.append(f'<circle cx="{p.real:.5f}" cy="{p.imag:.5f}" r="{r}" stroke="{col}" fill="{fill}"/>')
        circle(dx,23.5,'#126780','white')
        for p in pattern(6,pr):
            circle(p+dx,ro+e+h,'#126780','white')
            circle(p,ro,'#ac5225','#f9dfb5')
            circle(p,7,'#305469','#d7dfe7')
        for p in pattern(n+1,R):
            circle(p,rr,'#ac5225','#f9dfb5')
            circle(p,7,'#305469','#d7dfe7')
        paths.append(f'<path d="M-98 0H98M0 -95V95" stroke="#597580" stroke-dasharray="2 2"/><circle cx="{dx}" cy="0" r="1" fill="#bb3e1a"/><path d="M-50 -106h100m-100 -1v2m100 -2v2"/></g>')
        paths.append(f'<g font-size="3.7" font-family="Arial" fill="#223849"><text x="97" y="-3" text-anchor="end">+X</text><text x="0" y="100" text-anchor="middle">Disc centre at X = {dx:+g} mm   ·   red dot   /   roller axes on grey circles</text><text x="0" y="112" text-anchor="middle">100 mm reference    ·    print at actual size</text></g></svg>')
        (root/(key+'_index.svg')).write_text(''.join(paths),encoding='utf-8')


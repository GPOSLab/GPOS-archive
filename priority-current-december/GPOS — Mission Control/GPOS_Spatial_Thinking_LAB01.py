"""Disposable Art School geometry fixture, not a GPOS engine or WK edit.
Each tuple describes an occupied unit cube at integer x,y,z.
"""
import json
from itertools import product
from pathlib import Path
BASE=set(product(range(2),range(2),[0]))
A=BASE|{(0,0,1),(1,1,1)}
B=BASE|{(0,1,1),(1,0,1)}
def rotate(cells): return {(-y,x,z) for x,y,z in cells}
def project(cells,axis): return {tuple(v for i,v in enumerate(c) if i!=axis) for c in cells}
def move(cells,delta): return {tuple(a+b for a,b in zip(c,delta)) for c in cells}
def distances(cells): return sorted(sum((a-b)**2 for a,b in zip(p,q)) for p in cells for q in cells)
def visible_height(cells,x,y): return max((z for a,b,z in cells if (a,b)==(x,y)),default=-1)
def candidates(views,models): return [name for name,model in models.items() if all(project(model,axis)==mask for axis,mask in views.items())]
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
check('different labelled occupancy', A!=B)
for axis in range(3): check(f'equal silhouette axis {axis}',project(A,axis)==project(B,axis))
check('equal count does not establish identity',len(A)==len(B)==6)
rot=rotate(A)
check('rotation preserves count',len(rot)==len(A))
check('rotation preserves pair distances',distances(rot)==distances(A))
check('four quarter turns restore exact cells',rotate(rotate(rotate(rot)))==A)
check('known coordinate rotates correctly',rotate({(1,2,3)})=={(-2,1,3)})
views={axis:project(A,axis) for axis in range(3)}
check('both candidates retained from silhouettes',candidates(views,{'A':A,'B':B})==['A','B'])
check('height measurement distinguishes candidates',visible_height(A,0,0)==1 and visible_height(B,0,0)==0)
check('overlap flagged at occupied position',bool(A&move({(0,0,0)},(0,0,1))))
check('clear placement not flagged',not A&move({(0,0,0)},(0,0,2)))
receipt={'scope':'disposable synthetic voxel fixture; same-author checks; no original engine execution','checks':checks,'passed':len(checks),'silhouette_only_result':'HOLD_AMBIGUOUS','additional_observation':'height at labelled x=0,y=0 distinguishes these two candidates only','A':sorted(A),'B':sorted(B)}
if __name__=='__main__':
    print(json.dumps(receipt,indent=2))

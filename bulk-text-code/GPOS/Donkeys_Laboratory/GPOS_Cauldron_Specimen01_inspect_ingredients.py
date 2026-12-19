import ast, hashlib, json, zipfile
from pathlib import Path
import numpy as np, cv2
P=Path('/mnt/data/cauldron_ingredients')
sha=lambda b:hashlib.sha256(b).hexdigest()
files={p.name:sha(p.read_bytes()) for p in P.iterdir()}
with zipfile.ZipFile(next(P.glob('*033*'))) as a, zipfile.ZipFile(next(P.glob('*042*'))) as b, zipfile.ZipFile(next(P.glob('*PASS04*'))) as c, zipfile.ZipFile(next(P.glob('*Pressure*'))) as d:
 assert all(z.testzip() is None for z in (a,b,c,d))
 eye=a.read('artificial_eye.py');assert eye==b.read('engine/artificial_eye.py')
 ns={};exec(compile(eye,'artificial_eye.py','exec'),ns)
 masks={}
 # Synthetic, independently specified area: 20x20 and 10x40 = 400 pixels.
 for name,h,w,y,x in [('square',20,20,10,10),('rectangle',10,40,10,10),('translated_square',20,20,30,30)]:
  m=np.zeros((80,80),np.uint8);m[y:y+h,x:x+w]=255
  v=ns['inspect_mask'](m,80,80)
  masks[name]={k:v[k] for k in ('area_pixels','bounds_xywh','perimeter_px','polygon_iou')}
  assert v['area_pixels']==400
 bad=np.zeros((80,80),np.uint8);bad[10:30,10:30]=255;bad[15:20,15:20]=0
 try:ns['inspect_mask'](bad,80,80)
 except ValueError as e:hole=str(e)
 else:raise AssertionError('hole accepted')
 # Reuse exact AST statements for signal processing only; do not run pressure fixture or cross-Basket experiment.
 raw=c.read('a2/acoustic_lab.py').decode(); tree=ast.parse(raw)
 wanted={'SR','N','AMP','BASE','FACTOR','T','ENV'}; chunks=[]
 for node in tree.body:
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in wanted for t in node.targets):chunks.append(node)
  elif isinstance(node,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='ENV' for t in node.targets):chunks.append(node)
  elif isinstance(node,ast.FunctionDef) and node.name in ('tone','signal','frames','decode'):chunks.append(node)
 env={'np':np};exec(compile(ast.Module(body=chunks,type_ignores=[]),'PASS04 acoustic slice','exec'),env)
 hist=json.loads(d.read('evidence/acoustic_receipt.json'))
 freq=[r['frequency'] for r in hist['calculator_rows']];actual=list(env['decode'](env['signal'](freq)));assert actual==freq
 # Deliberate observation of information loss in a hypothetical area-only encoding.
 # Not a proposed final function, not pressure units. All three masks have same area.
 area_tone=[400+int(v['area_pixels']//2) for v in masks.values()]
 assert len(set(area_tone))==1
 r={'scope':'read-only donor inspection; disposable geometry and signal probes; no Qwen call, no product implementation','archive_sha256':files,'eye_source_sha256':sha(eye),'eye_results':masks,'eye_hole_refusal':hole,'pressure_donor_member_sha256':sha(c.read('a2/acoustic_lab.py')),'historical_pressure_frequencies_hz':freq,'recreated_decoded_frequencies_hz':actual,'hypothetical_area_only_encoding_hz':area_tone,'observation':'Equal area does not establish equal geometry or position. Numerical encoding can collapse distinct features. The historical pressure frequencies are not evidence of shape or meaning.'}
 print(json.dumps(r,indent=2));Path('/mnt/data/gpos_cauldron01/ingredient_receipt.json').write_text(json.dumps(r,indent=2)+'\n')

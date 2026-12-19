"""Same specimen, offline feature/signal experiment. Usage: python script.py donor_directory output_directory"""
import ast, hashlib, json, sys, zipfile, wave
from pathlib import Path
import cv2, numpy as np
sha=lambda b:hashlib.sha256(b).hexdigest()
P=Path(sys.argv[1]); O=Path(sys.argv[2]); O.mkdir(parents=True,exist_ok=True)
pins={'GPOS_WunderKinder_033_Artificial_Eye_2026-11-25.zip':'072383d7191379a5090d89c8358f9af25b80ebd6ab582aa034bb55f2b2fd9824','GPOS_Abominations_Technical_Transfer_PASS04_2026-11-26.zip':'12e45b96f0a0bdacdfcc23b0e3f9be295c4230f552d2db1de7c35be0af8390db'}
checks=[]
def check(name,v):
 assert v,name
 checks.append(name)
for f,h in pins.items():check('archive pin '+f,sha((P/f).read_bytes())==h)
with zipfile.ZipFile(P/next(iter(pins))) as z:
 eye=z.read('artificial_eye.py');check('Eye CRC',z.testzip() is None)
with zipfile.ZipFile(P/list(pins)[1]) as z:
 sound=z.read('a2/acoustic_lab.py');check('Soundtrack CRC',z.testzip() is None)
ns={};exec(compile(eye,'artificial_eye.py','exec'),ns)
tree=ast.parse(sound); wanted={'SR','N','AMP','BASE','FACTOR','T','ENV'}; chunks=[]
for node in tree.body:
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in wanted for t in node.targets):chunks.append(node)
 elif isinstance(node,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='ENV' for t in node.targets):chunks.append(node)
 elif isinstance(node,ast.FunctionDef) and node.name in ('tone','signal','frames','decode'):chunks.append(node)
env={'np':np};exec(compile(ast.Module(body=chunks,type_ignores=[]),'PASS04 acoustic slice','exec'),env)
# Six ordered fields. Area must be even; perimeter quantized to 0.1 pixel.
# Fixed framing/padding is not cryptographic identity. No real pressure units.
def encode(v):
 x,y,w,h=v['bounds_xywh'];a=v['area_pixels'];p=round(v['perimeter_px']*10)
 if a%2 or not 0<a<=2000 or not 0<p<=3000 or not all(0<=k<=80 for k in (x,y,w,h)):raise ValueError('FEATURE_RANGE')
 return (320,400+a//2,400+p,400+w,400+h,400+x,400+y,330,340,350)
def decode_pcm(pcm):
 if pcm.shape!=(80000,) or pcm.dtype!=np.dtype('<i2'):raise ValueError('FRAMING')
 f=env['decode'](pcm)
 if f[0]!=320 or f[7:]!=(330,340,350) or not np.array_equal(pcm,env['signal'](f)):raise ValueError('SIGNAL_NOT_CANONICAL')
 a=2*(f[1]-400);p=(f[2]-400)/10;w,h,x,y=(k-400 for k in f[3:7]);v={'area_pixels':a,'perimeter_px':p,'bounds_xywh':[x,y,w,h]}
 if encode(v)!=f:raise ValueError('DECODE_RANGE')
 return v
masks={}
for name,h,w,y,x in [('A',20,20,10,10),('B',10,40,10,10),('C',20,20,30,30)]:
 m=np.zeros((80,80),np.uint8);m[y:y+h,x:x+w]=255;masks[name]=m
m=np.zeros((80,80),np.uint8);m[10:30,10:20]=255;m[20:30,10:30]=255;masks['D']=m
masks['E']=np.fliplr(m[10:30,10:30]).copy();temp=np.zeros((80,80),np.uint8);temp[10:30,10:30]=masks['E'];masks['E']=temp
rows={};pcms={}
for k,m in masks.items():
 v=ns['inspect_mask'](m,80,80);f=encode(v);pcm=env['signal'](f);d=decode_pcm(pcm);pcms[k]=pcm
 check(k+' decoded features',d['area_pixels']==v['area_pixels'] and d['bounds_xywh']==v['bounds_xywh'] and abs(d['perimeter_px']-v['perimeter_px'])<=.050001)
 rows[k]={'eye':{x:v[x] for x in ('area_pixels','perimeter_px','bounds_xywh','polygon_iou')},'frequencies_hz':f,'decoded':d,'pcm_sha256':sha(pcm.tobytes())}
check('area-only collision A B C',len({rows[k]['frequencies_hz'][1] for k in 'ABC'})==1)
check('full sequence separates A B C',len({tuple(rows[k]['frequencies_hz']) for k in 'ABC'})==3)
check('mirror pair D E differs in pixels',not np.array_equal(masks['D'],masks['E']))
check('mirror pair D E same six features',rows['D']['decoded']==rows['E']['decoded'])
check('mirror pair D E same exact PCM',np.array_equal(pcms['D'],pcms['E']))
for name,p in [('truncated',pcms['A'][:-1]),('silence',np.zeros_like(pcms['A'])),('altered_sample',pcms['A'].copy()),('missing_marker',env['signal']((321,*rows['A']['frequencies_hz'][1:])) )]:
 if name=='altered_sample':p[200]+=1
 try:decode_pcm(p)
 except ValueError:check(name+' rejected',True)
 else:raise AssertionError(name)
# A different valid encoded tuple is still valid: no authenticity claim.
check('valid alternate packet decodes',decode_pcm(pcms['B'])==rows['B']['decoded'])
for f,h in pins.items():check('unchanged '+f,sha((P/f).read_bytes())==h)
# One 50-second audio specimen in A..E order; no acoustic/speaker test.
file=O/'GPOS_Cauldron01_Feature_Tones.wav'
with wave.open(str(file),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(8000);w.writeframes(np.concatenate(list(pcms.values())).tobytes())
with wave.open(str(file),'rb') as w:check('WAV round trip',w.getnframes()==400000 and w.readframes(400000)==np.concatenate(list(pcms.values())).tobytes())
r={'scope':'same-author synthetic masks and exact digital PCM; no live Qwen, product, or real acoustic validation','donor_pins':pins,'eye_sha256':sha(eye),'sound_sha256':sha(sound),'checks':checks,'rows':rows,'mirror_pixel_iou':float(np.count_nonzero((masks['D']>0)&(masks['E']>0))/np.count_nonzero((masks['D']>0)|(masks['E']>0))),'wav_sha256':sha(file.read_bytes()),'frame_fields':['marker','area','perimeter_0.1px','width','height','x','y','pad1','pad2','end'],'authorization':False,'final_invention':None}
(O/'GPOS_Cauldron01_LAB02_Receipt.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))

from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
from functools import lru_cache
import subprocess, tempfile
P=Path(__file__).resolve().parent
SR=44100; BPM=175; B=60/BPM; BAR=4*B; N=round(120*BAR*SR); rng=np.random.default_rng(505)
buses={k:np.zeros((N,2),np.float32) for k in ["drums","bass","lead","pad","piano","fx"]}
def t(d):return np.arange(round(d*SR))/SR
def f(m):return 440*2**((m-69)/12)
def env(x,d,a=.005,r=.05):return np.clip(x/a,0,1)*np.clip((d-x)/r,0,1)
def filt(y,kind,hz):return signal.sosfilt(signal.butter(2,hz,btype=kind,fs=SR,output='sos'),y)
def add(y,b,g=1,p=0,bus="drums"):
 i=round(b*B*SR); j=min(N,i+len(y));
 if j<=i:return
 buses[bus][i:j]+=y[:j-i,None]*np.array([np.sqrt((1-p)/2),np.sqrt((1+p)/2)])*g
@lru_cache(None)
def kick():
 x=t(.29); ph=2*np.pi*(48*x+145*(1-np.exp(-x*42))/42); y=np.tanh(2.6*np.sin(ph)*np.exp(-x*10)); return y*env(x,.29,.001,.045)
@lru_cache(None)
def clap():
 x=t(.18); n=filt(rng.normal(size=len(x)),'bandpass',[850,9500]); e=sum(np.exp(-np.maximum(x-a,0)*55)*(x>=a) for a in [0,.012,.024]); return .48*n*e*env(x,.18,.001,.035)
@lru_cache(None)
def hat(open=False):
 d=.20 if open else .065;x=t(d);n=filt(rng.normal(size=len(x)),'highpass',7300);return n*np.exp(-x*(18 if open else 62))*env(x,d,.001,.015)
@lru_cache(None)
def synth(m,l,kind,det=0):
 d=l*B;x=t(d); hz=f(m)*2**(det/1200); ph=2*np.pi*hz*x
 if kind=='bass':
  y=np.sin(ph)*.8+sum(np.sin(h*ph)/h for h in range(2,9))*.22; y=np.tanh(y*1.4)*np.exp(-x*3)
 elif kind=='lead':
  y=sum(sum(np.sin(h*ph*2**(v/1200))/h for h in range(1, min(17,int(13000/hz)))) for v in [-13,-5,0,5,13])/5; y=filt(y,'lowpass',6500); y=np.tanh(y*.8)
 elif kind=='piano':
  y=sum(np.sin(ph*h)*np.exp(-x*(3+h*.9))/h**.65 for h in range(1,9)); y*=.6
 else:
  y=sum(np.sin(ph*h)/h**1.15 for h in range(1,10)); y=filt(y,'lowpass',2200)*.45
 return y*env(x,d,.016 if kind=='pad' else .004,min(.1,d*.3))
chords=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)] # Am F C G
roots=[45,41,48,43]
# Original euphoric 8-bar melody, no external sample.
mel=[[(0,76,.5),(.5,76,.5),(1,79,1),(2,81,1),(3,79,.5),(3.5,76,.5)],[(0,77,1),(1,76,.5),(1.5,72,.5),(2,74,1),(3,76,1)],[(0,79,.5),(.5,79,.5),(1,84,1),(2,83,.5),(2.5,79,.5),(3,76,1)],[(0,74,1),(1,76,.5),(1.5,79,.5),(2,74,1),(3,71,1)],[(0,76,.5),(.5,79,.5),(1,81,1),(2,84,.5),(2.5,83,.5),(3,81,1)],[(0,77,1),(1,81,.5),(1.5,79,.5),(2,76,1),(3,72,1)],[(0,76,.5),(.5,79,.5),(1,84,1),(2,86,1),(3,84,.5),(3.5,79,.5)],[(0,83,1),(1,79,1),(2,74,.5),(2.5,76,.5),(3,76,1)]]


# v005: v004 melodic motif and drum synthesis retained. New arrangement, no TTS.
@lru_cache(None)
def expressive(m,l,mode,det=0):
 d=l*B;x=t(d);hz=f(m)*2**(det/1200)
 cents=(-90*np.exp(-x*12)+22*np.sin(2*np.pi*5.3*x)*np.minimum(x*4,1)) if mode=='cry' else (65*np.exp(-x*25)+28*np.sin(2*np.pi*6*x))
 ph=2*np.pi*np.cumsum(hz*2**(cents/1200))/SR
 if mode=='cry':
  y=sum(np.sin(h*ph)/h**1.35 for h in range(1,9));y=filt(y,'lowpass',3000)
  return y*env(x,d,.045,min(.15,d*.35))
 y=sum(sum(np.sin(h*ph*2**(v/1200))/h for h in range(1,min(14,int(14000/hz)))) for v in [-17,0,17])/3
 return filt(np.tanh(y*2.3),'lowpass',7000)*env(x,d,.008,min(.085,d*.3))
# Dialogue cue windows in bars, duration in beats. Original voice clips not yet supplied.
cues={6:(2.6,'Ой, щас спою!'),22:(2.6,'Щас спою!'),54:(2.6,'Короткая реплика'),62:(2.6,'Ой, щас спою!'),94:(2.6,'Щас спою!'),116:(12,'Ты заходи, если что')}
for bar in range(116):
 b=bar*4;c=chords[bar%4];root=roots[bar%4];cue=bar in cues
 section='intro' if bar<8 else 'euphoria' if bar<24 else 'power' if bar<40 else 'cry' if bar<56 else 'rise' if bar<64 else 'scream' if bar<80 else 'melody' if bar<96 else 'final' if bar<112 else 'outro'
 drive=section in ['euphoria','power','scream','melody','final'] or (section=='intro' and bar>=4) or (section=='cry' and bar>=48) or (section=='rise' and bar>=60)
 heavy=section in ['power','scream','final'];gentle=section in ['intro','cry','outro']
 for m in c:
  for det,p in [(-12,-.92),(12,.92)]:add(synth(m,3.95,'pad',det),b,.068 if gentle else .048,p,'pad')
  if gentle or section=='melody':add(synth(m+12,3.95,'pad',5),b,.026,(-1)**m*.65,'pad')
 if cue:
  for q,m in [(2.78,root-12),(3.48,root-5)]:
   x=t(.43*B);hz=f(m);y=np.tanh(1.7*np.sin(2*np.pi*hz*x)+.28*np.sin(4*np.pi*hz*x))*env(x,.43*B,.008,.04);add(y,b+q,.45,0,'bass')
 else:
  if drive:
   for k in range(4):
    if bar in [7,23,39,63,79,95,111] and k==3:continue
    add(kick(),b+k,.70 if heavy else .57);add(hat(True),b+k+.5,.11 if heavy else .085,(-1)**k*.64);add(synth(root,.43,'bass'),b+k+.5,.34 if heavy else .27,0,'bass')
    if k%2:add(clap(),b+k,.25 if heavy else .20)
    if heavy:
     add(hat(),b+k+.25,.045,-.72);add(hat(),b+k+.75,.045,.72)
     if (k+bar)%3==0:add(synth(root+12,.35,'bass',-9),b+k+.52,.09,0,'bass')
   if bar%8==3:add(clap(),b+3.75,.09,.55)
  if gentle or section=='melody':
   for q in [0,.75,1.5,2.5,3.25]:
    for m in c:add(synth(m+12,.55,'piano'),b+q,.044 if drive else .07,(-1)**m*.55,'piano')
  if section in ['power','scream','final','rise']:
   for i in range(8):add(synth(c[(i+bar)%3]+(24 if i%4==3 else 12),.38,'piano'),b+i*.5,.065,(-1)**i*.76,'piano')
  if bar>=2:
   notes=mel[bar%8]
   if section in ['cry','outro']:
    for at,m,d in [(0,notes[0][1],1.75),(2,notes[-1][1],1.75)]:
     for det,p,g in [(0,0,.15),(-8,-.85,.06),(9,.85,.06)]:add(expressive(m,d,'cry',det),b+at,g,p,'lead')
   elif section in ['euphoria','power','scream','melody','final']:
    for at,m,d in notes:
     scream=section=='scream' or (section=='final' and bar>=104);fn=expressive if scream else synth;kind='scream' if scream else 'lead';g=.155 if heavy else .13
     for det,p,amp in [(0,0,g),(-11,-.9,g*.39),(11,.9,g*.39)]:add(fn(m,d,kind,det),b+at,amp,p,'lead')
     if heavy:add(fn(m+12,d,kind,-3),b+at,g*.12,.42,'lead')
     if section in ['melody','final'] and at in [0,2]:add(expressive(m-12,d,'cry'),b+at,g*.5,-.32,'lead')
   elif section=='rise' or section=='intro':
    for at,m,d in notes:add(synth(m,d,'piano'),b+at,.09,(-1)**int(at*2)*.65,'lead')
 if bar in [7,23,39,55,63,79,95,111]:
  for k in range(8):add(clap(),b+2+k/4,.055+k*.014,(-1)**k*.55)
  x=t(BAR);add(filt(rng.normal(size=len(x)),'highpass',3800)*(x/BAR)**2*env(x,BAR,.1,.065),b,.14,.3,'fx')
 if bar in [8,24,40,64,80,96,112]:
  x=t(1.5);y=np.sin(2*np.pi*(37*x+30*(1-np.exp(-x*8))/8))*np.exp(-x*4);add(y*env(x,1.5,.003,.1),b,.25,0,'fx');add(filt(rng.normal(size=len(x)),'highpass',4900)*np.exp(-x*4)*env(x,1.5,.002,.1),b,.18,-.44,'fx')
# Stereo reflections and rhythmic delays, mono bass retained.
master=np.zeros((N,2),np.float32)
for name in list(buses):
 x=buses.pop(name)
 if name!='bass':
  wet=np.zeros_like(x);amt=.11 if name=='drums' else .69
  for i,sec in enumerate([.019,.043,.079,.137,.229,.373,.541]):
   off=round(sec*SR);sos=signal.butter(2,max(1800,6500-i*600),fs=SR,output='sos').astype(np.float32);z=signal.sosfilt(sos,x[:-off,::-1] if i%2 else x[:-off],axis=0);wet[off:]+=z*(amt*.20*np.exp(-sec*3.5));del z
  if name in ['lead','piano']:
   for sec,g in [(B*.75,.20),(B*1.5,.10),(B*2.25,.05)]:
    off=round(sec*SR);wet[off:]+=x[:-off,::-1]*g
  x+=wet;del wet
 master+=x;del x
for bar,(duration,_) in cues.items():
 if bar==116:continue
 i=round(bar*BAR*SR);n=round(duration*B*SR);r=round(.035*SR);gain=np.full(n,.10,np.float32);gain[:r]=np.linspace(1,.10,r);gain[-r:]=np.linspace(.10,1,r);master[i:i+n]*=gain[:,None]
end=round(115.75*BAR*SR);fade=round(.50*SR);master[end-fade:end]*=np.linspace(1,0,fade,dtype=np.float32)[:,None];master[end:]=0
# Optional authorized original clips in voice_slots/bar_NNN.wav. No clone or TTS.
loaded=[]
for bar,(duration,_) in cues.items():
 path=P/'voice_slots'/f'bar_{bar:03d}.wav'
 if not path.exists():continue
 sr,y=wavfile.read(path)
 if np.issubdtype(y.dtype,np.integer):y=y.astype(np.float32)/max(abs(np.iinfo(y.dtype).min),np.iinfo(y.dtype).max)
 else:y=y.astype(np.float32)
 if y.ndim==2:y=y.mean(axis=1)
 y=signal.resample_poly(y,SR//np.gcd(SR,sr),sr//np.gcd(SR,sr));limit=round(duration*B*SR)
 if len(y)>limit:raise ValueError(f'{path.name}: clip too long for slot; adjust arrangement rather than cut')
 y*=.58/max(.001,np.max(np.abs(y)));i=round(bar*BAR*SR);master[i:i+len(y)]+=y[:,None];loaded.append(path.name)
np.tanh(master*1.05,out=master);master*=.93/max(.001,np.max(np.abs(master)));assert np.isfinite(master).all()
name='GPOS_Happy_Hardcore_005_Extended';wavfile.write(P/(name+'.wav'),SR,(master*32767).astype(np.int16));subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(P/(name+'.wav')),'-codec:a','libmp3lame','-b:a','256k',str(P/(name+'.mp3'))],check=True)
print('seconds',len(master)/SR,'peak',float(np.max(np.abs(master))),'clipped',int(np.sum(abs(master)>=1)),'voice clips',loaded,'stereo correlation',np.corrcoef(master.T)[0,1])

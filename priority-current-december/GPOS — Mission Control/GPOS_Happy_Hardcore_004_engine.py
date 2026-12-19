from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
from functools import lru_cache
import subprocess, tempfile
P=Path(__file__).resolve().parent
SR=44100; BPM=175; B=60/BPM; BAR=4*B; N=round(44*BAR*SR); rng=np.random.default_rng(503)
mix=np.zeros((N,2),np.float32)
buses={k:np.zeros_like(mix) for k in ["drums","bass","lead","pad","piano","fx","voice"]}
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

# Reuse 003 chord, melody, kick, clap, bass and voice synthesis primitives.
# Expand to 44 bars, with deliberate vocal/low-frequency call-response sections.
for bar in range(40):
 b=bar*4;c=chords[bar%4];root=roots[bar%4]
 full=8<=bar<16 or 24<=bar<32 or 36<=bar<40
 breakdown=16<=bar<22 or 32<=bar<36
 dialog=bar in [6,19,33]
 for m in c:
  for det,p in [(-12,-.92),(12,.92)]:add(synth(m,3.95,'pad',det),b,.058 if full else .078,p,'pad')
 for q in [0,.75,1.5,2.5,3.25]:
  if dialog:continue
  for m in c:add(synth(m+12,.55,'piano'),b+q,.043 if full else .06,(-1)**m*.55,'piano')
 if not breakdown and not dialog:
  for k in range(4):
   if bar in [7,23,35] and k>=3:continue
   add(kick(),b+k,.68 if full else .48)
   add(hat(True),b+k+.5,.10 if full else .07,(-1)**k*.62)
   add(synth(root,.43,'bass'),b+k+.5,.34 if full else .19,0,'bass')
   if k%2:add(clap(),b+k,.24 if full else .15)
   if full:
    add(hat(),b+k+.25,.048,-.72);add(hat(),b+k+.75,.045,.72)
 elif dialog:
  # Sub answers AFTER the phrase rather than masking it.
  for q,m in [(2.75,root),(3.5,root+7)]:
   x=t(.45*B); hz=f(m-12); y=np.tanh(1.8*np.sin(2*np.pi*hz*x)+.35*np.sin(4*np.pi*hz*x))*env(x,.45*B,.008,.045);add(y,b+q,.44,0,'bass')
 if (full or breakdown or bar>=4) and not dialog:
  for at,m,d in mel[bar%8]:
   y=synth(m,d,'lead' if full else 'piano');g=.17 if full else .085;bus='lead' if full else 'piano';add(y,b+at,g,0,bus)
   if full:
    add(synth(m,d,'lead',-11),b+at,g*.33,-.92,bus);add(synth(m,d,'lead',11),b+at,g*.33,.92,bus)
    add(synth(m+12,d,'lead',-4),b+at,g*.13,.35,bus)
 if bar in [7,23,35]:
  for k in range(8):add(clap(),b+2+k/4,.07+k*.014,(-1)**k*.48)
 if bar in [7,22,34]:
  d=BAR;x=t(d);n=filt(rng.normal(size=len(x)),'highpass',4200);add(n*(x/d)**2*env(x,d,.1,.08),b,.17,.45,'fx')
 if bar in [8,24,36]:
  x=t(1.4);add(filt(rng.normal(size=len(x)),'highpass',4500)*np.exp(-x*3)*env(x,1.4,.002,.1),b,.21,-.45,'fx')
# Temporary local TTS guide, NOT the cartoon's actor, not a voice clone.
# Supply original/licensed or Owner-recorded voice files later in place of these placeholders.
with tempfile.TemporaryDirectory() as td:
 for idx,(beat,phrase,final) in enumerate([(24,'Ой, щас спою!',False),(76,'Щас спою!',False),(132,'Ой, щас спою!',False),(166,'Ты заходи, если что.',True)]):
  path=Path(td)/f'{idx}.wav';subprocess.run(['espeak','-v','ru','-s','175' if not final else '135','-p','32','-a','135','-w',str(path),phrase],check=True)
  sr,y=wavfile.read(path);y=y.astype(float)/32768;y=signal.resample_poly(y,SR//np.gcd(sr,SR),sr//np.gcd(sr,SR));y=np.trim_zeros(y);y=filt(y,'highpass',110);y=filt(y,'lowpass',5800);y=np.tanh(1.5*y/max(.001,np.max(abs(y))))*.7
  if not final:
   # Fit guide into a 2.65-beat window, preserve call/response gap.
   limit=int(2.65*B*SR)
   if len(y)>limit:y=signal.resample(y,limit)
  y*=env(np.arange(len(y))/SR,len(y)/SR,.008,.025)
  add(y,beat,.64 if final else .56,0,'voice')
# Spacious stereo using cross-channel dotted-eighth delays and a diffuse room.
def delayed(y,sec):
 o=np.zeros_like(y);n=round(sec*SR)
 if n<len(y):o[n:]=y[:-n]
 return o
def room(x,amount):
 wet=np.zeros_like(x)
 for i,delay in enumerate([.019,.029,.047,.073,.109,.151,.213,.287,.397,.541,.711]):
  z=delayed(x[:,::-1] if i%2 else x,delay)
  z=signal.sosfilt(signal.butter(2, max(1800,6900-i*420),fs=SR,output='sos'),z,axis=0)
  wet+=z*((-1 if i%4==2 else 1)*np.exp(-delay*4)*.21)
 return x+wet*amount
for k in ['lead','piano','pad','fx']:
 x=buses[k];x=room(x, .58 if k=='lead' else .76)
 if k in ['lead','piano']:
  x+=delayed(x[:,::-1],B*.75)*.19+delayed(x,B*1.5)*.10
 buses[k]=x
# Keep lows mono, add only moderate room on percussion.
buses['drums']=room(buses['drums'],.15)
# Final music fade before dry sign-off, preserve a genuine pause.
end=int(160*B*SR); fade=int(.35*SR)
for k in buses:
 if k=='voice':continue
 buses[k][end-fade:end]*=np.linspace(1,0,fade)[:,None];buses[k][end:]=0
music=sum(buses[k] for k in buses if k!='voice')
# Clear space for spoken cues; final line is intentionally dry.
for beat in [24,76,132]:
 i=int(beat*B*SR);n=int(2.65*B*SR);r=int(.045*SR);duck=np.ones(n);duck[:r]=np.linspace(1,.27,r);duck[r:-r]=.27;duck[-r:]=np.linspace(.27,1,r);music[i:i+n]*=duck[:,None]
# No irreversible stereo widening on sub. Master peak controlled, no clipped samples.
for name,x in [('GPOS_Happy_Hardcore_004_Vocal_Guide',music+buses['voice']),('GPOS_Happy_Hardcore_004_Instrumental',music)]:
 x=np.tanh(x*1.12);x*=.93/max(.001,np.max(np.abs(x)));assert np.isfinite(x).all();wavfile.write(P/(name+'.wav'),SR,(x*32767).astype(np.int16));subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(P/(name+'.wav')),'-codec:a','libmp3lame','-b:a','256k',str(P/(name+'.mp3'))],check=True);print(name,'seconds',len(x)/SR,'peak',np.max(abs(x)),'stereo correlation',np.corrcoef(x.T)[0,1])

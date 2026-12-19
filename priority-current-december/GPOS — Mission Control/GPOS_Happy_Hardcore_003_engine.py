from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
from functools import lru_cache
P=Path(__file__).resolve().parent
SR=44100; BPM=175; B=60/BPM; BAR=4*B; N=round(32*BAR*SR); rng=np.random.default_rng(503)
mix=np.zeros((N,2),np.float32)
def t(d):return np.arange(round(d*SR))/SR
def f(m):return 440*2**((m-69)/12)
def env(x,d,a=.005,r=.05):return np.clip(x/a,0,1)*np.clip((d-x)/r,0,1)
def filt(y,kind,hz):return signal.sosfilt(signal.butter(2,hz,btype=kind,fs=SR,output='sos'),y)
def add(y,b,g=1,p=0):
 i=round(b*B*SR); j=min(N,i+len(y));
 if j<=i:return
 mix[i:j]+=y[:j-i,None]*np.array([np.sqrt((1-p)/2),np.sqrt((1+p)/2)])*g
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
for bar in range(32):
 b=bar*4;c=chords[bar%4];root=roots[bar%4]; full=8<=bar<16 or 24<=bar<32; breakdown=16<=bar<22
 for m in c:
  for det,p in [(-8,-.7),(8,.7)]:add(synth(m,3.95,'pad',det),b,.055 if full else .085,p)
 for q in [0,.75,1.5,2.5,3.25]:
  for m in c: add(synth(m+12,.55,'piano'),b+q,.045 if full else .065,(-1)**m*.3)
 if not breakdown:
  for k in range(4):
   if bar==23 and k>=3:continue
   add(kick(),b+k,.68 if full else .48);add(hat(True),b+k+.5,.10 if full else .07,.35);add(synth(root,.43,'bass'),b+k+.5,.34 if full else .19)
   if k%2: add(clap(),b+k,.24 if full else .15)
   if full:add(hat(),b+k+.25,.048,-.35);add(hat(),b+k+.75,.045,-.4)
 if full or breakdown or bar>=4:
  for at,m,d in mel[bar%8]:
   y=synth(m,d,'lead' if full else 'piano');g=.17 if full else .085;add(y,b+at,g)
   if full:
    add(synth(m+12,d,'lead',-4),b+at,g*.20,.2);add(y,b+at+.75,g*.22,-.66);add(y,b+at+1.5,g*.12,.66)
 if bar in [7,23]:
  for k in range(8):add(clap(),b+2+k/4,.07+k*.014,(-1)**k*.28)
 if bar in [6,22]:
  d=2*BAR;x=t(d); n=filt(rng.normal(size=len(x)),'highpass',4200);add(n*(x/d)**2*env(x,d,.1,.08),b,.17,.2)
 if bar in [8,24]:
  x=t(1.4);add(filt(rng.normal(size=len(x)),'highpass',4500)*np.exp(-x*3)*env(x,1.4,.002,.1),b,.21,-.25)
# End on a clean abrupt accent, brief fade prevents clicks.
fade=round(.12*SR);mix[-fade:]*=np.linspace(1,0,fade)[:,None];mix=np.tanh(mix*1.15);mix*=.94/np.max(np.abs(mix));assert np.isfinite(mix).all();wavfile.write(P/'GPOS_Shchas_Spoyu_Happy_Hardcore_003.wav',SR,(mix*32767).astype(np.int16));print(len(mix)/SR, np.max(np.abs(mix)),np.sqrt(np.mean(mix**2)))

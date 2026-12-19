from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal
import hashlib

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'GPOS_Liquid_DnB_174_demo.wav'
OUT=HERE/'GPOS_Liquid_Punk_DnB_002.wav'
SR,raw=wavfile.read(SOURCE)
assert SR==44100 and raw.ndim==2
original=raw.astype(np.float32)/32768
BPM=174; beat=60/BPM; bar=4*beat; bars=44
N=round(bars*bar*SR); rng=np.random.default_rng(174002)
mix=np.zeros((N,2),np.float32)

def ix(t): return round(t*SR)
def freq(m): return 440*2**((m-69)/12)
def filt(x,kind,f): return signal.sosfilt(signal.butter(2,f,btype=kind,fs=SR,output='sos'),x,axis=0).astype(np.float32)
def env(t,d,a=.012,r=.07): return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def add(y,start,gain=1,pan=0):
    i=ix(start); j=min(N,i+len(y));
    if j<=i: return
    y=y[:j-i]
    if y.ndim==1: y=y[:,None]*np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)])
    mix[i:j]+=gain*y

def bed(start,srcbar,count,gain=1,lowpass=None,highpass=None,fade=.02):
    y=original[ix(srcbar*bar):ix((srcbar+count)*bar)].copy()
    if lowpass:y=filt(y,'lowpass',lowpass)
    if highpass:y=filt(y,'highpass',highpass)
    n=min(ix(fade),len(y)//2); y[:n]*=np.linspace(0,1,n)[:,None];y[-n:]*=np.linspace(1,0,n)[:,None]
    add(y,start*bar,gain)

# Preserved first-generation recording, then an arranged extension of the same material.
bed(0,0,16,.88)
bed(16,0,8,.67,lowpass=1800,fade=.1)
bed(24,0,8,.79)
bed(32,8,8,.78)
bed(40,0,4,.68,lowpass=3500,fade=.12)
roots=[38,34,29,36] # measured D, Bb, F, C bass roots in source

# Original harmonic vocal synthesizer: glottal harmonic source + moving vowel formants.
formants={'oo':(340,850,2450),'ah':(800,1320,2800),'ee':(310,2350,3100),'oh':(450,950,2650)}
def voice(m,d,v1='oo',v2='ah'):
    t=np.arange(ix(d))/SR
    f0=freq(m)*(1+.009*np.sin(2*np.pi*5.3*t)*np.minimum(t/.18,1)-.025*np.exp(-t/.045))
    ph=2*np.pi*np.cumsum(f0)/SR
    q=np.clip((t/d-.22)/.55,0,1); q=q*q*(3-2*q)
    centers=np.array(formants[v1])[:,None]*(1-q)+np.array(formants[v2])[:,None]*q
    y=np.zeros(len(t))
    for h in range(1,min(38,int(10000/freq(m)))+1):
        hf=f0*h
        w=(.15+sum(g*np.exp(-.5*((hf-c)/bw)**2) for c,bw,g in zip(centers,[100,155,230],[1.0,.70,.32])))/(h**.78)
        y+=w*np.sin(h*ph+.13*h)
    breath=filt(rng.standard_normal(len(t)),'bandpass',[1100,5500])*.035
    y=(y+breath)*env(t,d,.095,.19)*(1+.035*np.sin(2*np.pi*4*t))
    return (y/(np.max(np.abs(y))+1e-8)).astype(np.float32)

def sing(at,m,beats,v1='oo',v2='ah',gain=.14):
    y=voice(m,beats*beat,v1,v2)
    add(y,at*bar,gain,0)
    for delay,g,p in [(0.75*beat,.25,-.64),(1.5*beat,.14,.64),(2.25*beat,.07,-.45)]:add(y,at*bar+delay,gain*g,p)
    if beats>=2:
        add(voice(m+12,beats*beat,v1,v2),at*bar+.025,gain*.16,.35)

# Motif, breakdown, and return; all wordless, no external vocal recordings.
phrases=[(8,69,3,'oo','ah'),(9,72,2,'ah','ee'),(9.5,74,2,'ee','ah'),(10,72,3,'oh','ah'),(11,65,3,'oo','oh'),(12,69,3,'oo','ah'),(13,72,2,'ah','ee'),(13.5,69,2,'ee','oo'),(14,67,3,'oh','ah'),(15,65,3,'ah','oo')]
for a,m,d,v,w in phrases: sing(a,m,d,v,w,.15)
for a,m,d,v,w in [(16,74,5,'oo','ah'),(17.5,72,2,'ee','oh'),(18,70,5,'oh','ah'),(20,69,5,'oo','ah'),(21.5,72,2,'ee','oh'),(22,67,5,'ah','oo'),(23.5,69,1.5,'oo','ah')]:sing(a,m,d,v,w,.19)
for a,m,d,v,w in phrases:sing(a+24,m,d,v,w,.15)

# Detuned, picked power chords, nonlinear amp model and cabinet-like filters.
def guitar(root,d,detune,mute):
    t=np.arange(ix(d))/SR; y=np.zeros_like(t)
    for k,m in enumerate([root,root+7,root+12]):
        f=freq(m)*2**(detune/1200); p=2*np.pi*f*t; z=np.zeros_like(t)
        for h in range(1,min(22,int(7200/f))+1):
            z+=np.sin(h*p+.22*h+k*.3)*np.exp(-t*(2.2 if mute else .9)*h**.55)*np.sin(h*.58)/(h**.8)
        y+=z*(1 if k==0 else .65)
    y+=.025*rng.standard_normal(len(t))*np.exp(-t/.012)
    y=np.tanh(y*2.8); y=filt(y,'highpass',130);y=filt(y,'lowpass',3400)
    y*=env(t,d,.004,min(.06,d*.35))*np.exp(-t*(9 if mute else .8))
    return y.astype(np.float32)
for b in range(24,40):
    root=roots[(b//2)%4]+12
    pattern=[(0,.44),(0.5,.44),(1,.88),(2,.44),(2.5,.44),(3,.85)] if b<32 else [(0,1.8),(2,.42),(2.5,.42),(3,.82)]
    for at,d in pattern:
        for det,p in [(-7,-.85),(8,.85)]:add(guitar(root,d*beat,det,d<.6),b*bar+at*beat,.13 if b<32 else .16,p)

# Additional original drum fills and risers at transitions.
def snare(d=.13):
    t=np.arange(ix(d))/SR; noise=filt(rng.standard_normal(len(t)),'bandpass',[700,9500]); body=np.sin(2*np.pi*(180*t+6*(1-np.exp(-t*35))))
    return ((noise*.65*np.exp(-t*23)+body*.35*np.exp(-t*32))*env(t,d,.001,.015)).astype(np.float32)
def kick(d=.18):
    t=np.arange(ix(d))/SR; ph=2*np.pi*(48*t+95*(1-np.exp(-t*42))/42)
    return (np.sin(ph)*np.exp(-t*17)*env(t,d,.001,.02)).astype(np.float32)
def sweep(d):
    t=np.arange(ix(d))/SR; x=rng.standard_normal(len(t)); out=np.zeros(len(t));
    for i in range(12):
        a=round(len(t)*i/12);z=round(len(t)*(i+1)/12); out[a:z]=filt(x[a:z],'bandpass',[220*1.3**i,1000*1.19**i])
    return (out*(t/d)**1.5*env(t,d,.02,.04)).astype(np.float32)
for b in [15,23,31,39]:
    for k in range(8):add(snare(),b*bar+(2+k/4)*beat,.065+.008*k,(-1)**k*.25)
    add(sweep(2*bar),(b-1)*bar,.12)
for b in [24,32]:
    add(kick(),b*bar,.21); t=np.arange(ix(1.3))/SR; crash=filt(rng.standard_normal(len(t)),'highpass',5000)*np.exp(-t*4)*env(t,1.3,.002,.15);add(crash,b*bar,.12,.38)
# Final fade and gentle peak control, no clipped samples.
fade=ix(2.0); mix[-fade:]*=np.linspace(1,0,fade)[:,None]
mix=np.tanh(mix*1.13); mix*=.94/max(np.max(np.abs(mix)),1e-9)
wavfile.write(OUT,SR,(mix*32767).astype(np.int16))
print('seconds',len(mix)/SR,'peak',np.max(np.abs(mix)),'rms',np.sqrt(np.mean(mix**2)),'finite',np.isfinite(mix).all())
print('source sha256',hashlib.sha256(SOURCE.read_bytes()).hexdigest())

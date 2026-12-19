"""GPOS Kislocello 001: original hybrid bowed-string / acid oscillator.
Import-safe; no sampled instruments, no external generator. Python + NumPy/SciPy.
Run directly to render a three-stage audition. FFmpeg optional for MP3.
"""
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
import subprocess, shutil
SR=44100

def kislocello(midi, duration, acid=0.0, seed=0, accent=0.65, glide_from=None, sr=SR):
    """Mono float audio. acid: scalar or (start,end); optional MIDI portamento."""
    if duration <= 0 or sr < 16000: raise ValueError('invalid duration or sample rate')
    x=np.arange(round(duration*sr))/sr
    a=np.asarray(acid,dtype=float).ravel()
    if len(a) not in (1,2) or not np.all(np.isfinite(a)) or np.any((a<0)|(a>1)):
        raise ValueError('acid must be 0..1, scalar or pair')
    morph=np.full_like(x,a[0]) if len(a)==1 else np.linspace(a[0],a[1],len(x))
    rng=np.random.default_rng(seed)
    hz=440*2**((midi-69)/12)
    vibrato=(22+10*np.sin(2*np.pi*.71*x))*np.sin(2*np.pi*5.1*x)*(1-np.exp(-x*4))
    cents=vibrato*(1-.8*morph)
    if glide_from is not None: cents+=100*(glide_from-midi)*np.exp(-x/.045)
    f=hz*2**(cents/1200)
    phase=2*np.pi*np.cumsum(f)/sr
    # Resonant acid low-pass: continuous swept cutoff, high Q, evaluated per harmonic.
    pulse=(.5+.5*np.sin(2*np.pi*3.9*x+.2))**2
    cutoff=230+(3000+1200*accent)*(.64*np.exp(-x*6)+.36*pulse)
    q=5.2+2*accent
    bowed=np.zeros_like(x); acidwave=np.zeros_like(x)
    for h in range(1,min(65,int(.45*sr/(hz*1.15)))):
        hf=h*hz
        # Broad approximate cello body modes and darker upper partials.
        body=.31+1.15*np.exp(-.5*((hf-250)/100)**2)+.85*np.exp(-.5*((hf-520)/180)**2)+.57*np.exp(-.5*((hf-1050)/300)**2)
        strength=body/h**1.13*(.88+.12*np.sin(h*1.62))
        bowed+=strength*np.sin(h*phase+.045*h*np.sin(2*np.pi*1.31*x+h*.4))
        ratio=h*f/cutoff
        response=1/np.sqrt((1-ratio**2)**2+(ratio/q)**2)
        response_phase=-np.arctan2(ratio/q,1-ratio**2)
        acidwave+=np.sin(h*phase+response_phase)*response/h
    noise=signal.sosfilt(signal.butter(2,[700,4700],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(x)))
    bowed=(bowed*.53+noise*(.024+.045*np.exp(-x*17)))*(.93+.07*np.sin(2*np.pi*3*x))
    acidwave=np.tanh(acidwave*(1.1+accent*.55))*.82
    # Shared pitch and morphing excitation, not two unrelated sampled instruments.
    y=(1-morph)*bowed+morph*acidwave
    attack=.068*(1-morph)+.006*morph
    release=np.minimum(duration*.28,.12)
    envelope=np.minimum(x/attack,1)*np.minimum((duration-x)/release,1)
    return y*envelope*(.83+.17*accent)

def render():
    bpm=128; beat=60/bpm; bar=beat*4; section=4*bar
    total=section*3+1.0; out=np.zeros((round(total*SR),2))
    # Original four-bar melody, repeated exactly to compare timbre.
    notes=[(0,45,1.5),(1.5,52,.5),(2,57,1.5),(3.5,55,.5),
           (4,53,1.5),(5.5,52,.5),(6,48,1.85),
           (8,48,1),(9,55,1),(10,60,1.5),(11.5,59,.5),
           (12,55,1),(13,52,.5),(13.5,50,.5),(14,45,1.9)]
    for stage in range(3):
        previous=None
        for j,(b,m,d) in enumerate(notes):
            a=0 if stage==0 else ((b/16,min(1,(b+d)/16)) if stage==1 else 1)
            y=kislocello(m,d*beat,a,100+j,.9 if j%3==0 else .48,previous if stage==2 else None)
            i=round((stage*section+b*beat)*SR)
            out[i:i+len(y),:]+=y[:,None]*.65
            # Short opposite-side room reflections; restrained rhythmic echo in acid stage.
            for delay,p,amount in [(0.023,0,.15),(.037,1,.12),(.083,0,.055),(.112,1,.05),(beat*.75,stage%2,.10 if stage==2 else .045)]:
                k=i+round(delay*SR); n=min(len(y),len(out)-k)
                if n>0: out[k:k+n,p]+=y[:n]*amount
            previous=m
    out=signal.sosfilt(signal.butter(2,35,btype='highpass',fs=SR,output='sos'),out,axis=0)
    out*=.87/np.max(np.abs(out)); out[-2205:]*=np.linspace(1,0,2205)[:,None]
    assert np.isfinite(out).all() and np.max(np.abs(out))<1
    return out

if __name__=='__main__':
    p=Path(__file__).resolve().parent; y=render()
    wav=p/'GPOS_Kislocello_001.wav'; mp3=p/'GPOS_Kislocello_001.mp3'
    if wav.exists() or mp3.exists(): raise FileExistsError('Preserve prior render; use separate folder')
    wavfile.write(wav,SR,np.round(y*32767).astype(np.int16))
    if shutil.which('ffmpeg'):
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-n','-i',str(wav),'-codec:a','libmp3lame','-b:a','256k',str(mp3)],check=True)
    print(f'{len(y)/SR:.3f}s peak={np.max(np.abs(y)):.3f} stereo_side_rms={np.sqrt(np.mean(((y[:,0]-y[:,1])/2)**2)):.5f}')

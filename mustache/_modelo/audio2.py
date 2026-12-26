import numpy as np, wave
SR=44100;D=16;n=SR*D;a=np.zeros(n);np.random.seed(1)
def add(t,s,g=1):
    i=int(t*SR);e=min(n,i+len(s));a[i:e]+=g*s[:e-i]
tt=lambda d:np.arange(int(d*SR))/SR
def kick():
    t=tt(.35);f=50+90*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    t=tt(.06);return np.random.randn(len(t))*np.exp(-t*70)*.25
def whoosh():
    t=tt(.3);x=np.random.randn(len(t));x=np.convolve(x,np.ones(30)/30,'same');return x*np.sin(np.pi*t/.3)*1.5
def pop(f=900):
    t=tt(.12);return np.sin(2*np.pi*(f+700*np.exp(-t*40))*t)*np.exp(-t*35)
def chime(f=1046):
    t=tt(.6);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*6)*.6
beat=60/116;t=0
while t<D-.3:
    add(t,kick(),.55);add(t+beat/2,hat(),.5);t+=beat
for i in range(5):
    s=2.2+2.0*i;add(s-.15,whoosh(),.35);add(s+.15,pop(700+90*i),.5)
add(12.2,chime(784),.5);add(12.2,chime(1175),.3);add(12.5,chime(1568),.25)
f=np.ones(n);fl=int(.8*SR);f[-fl:]=np.linspace(1,0,fl);a*=f;a=a/np.max(np.abs(a))*.85
w=wave.open('/home/user/work/reel2/audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype(np.int16).tobytes());w.close()

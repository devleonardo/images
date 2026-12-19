import numpy as np, wave
SR=44100;D=16;n=SR*D;a=np.zeros(n)
def add(t,s,g=1):
    i=int(t*SR);e=min(n,i+len(s));a[i:e]+=g*s[:e-i]
tt=lambda d:np.arange(int(d*SR))/SR
def kick():
    t=tt(.35);f=50+90*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    t=tt(.06);return np.random.randn(len(t))*np.exp(-t*70)*.25
def pop(f=900):
    t=tt(.12);return np.sin(2*np.pi*(f+700*np.exp(-t*40))*t)*np.exp(-t*35)
def chime(f=1046):
    t=tt(.5);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*7)*.6
bpm=112;beat=60/bpm
t=0
while t<D-.3:
    if not(5.6<=t<7.0): add(t,kick(),.55)
    add(t+beat/2,hat(),.6 if t<5.6 else .4)
    t+=beat
for i,x in enumerate([0.02,1.5,2.1,2.6,3.1,3.55,3.95,4.3]): add(x,pop(800+60*i),.5)
add(5.6,np.sin(2*np.pi*55*tt(1.2))*np.exp(-tt(1.2)*2.5),.6)
for i,x in enumerate([8.3,8.85,9.4,9.95,10.5,11.05]): add(x,chime([1046,1175,1318,1397,1568,1760][i]),.35)
add(13.0,chime(784),.5);add(13.0,chime(1175),.3)
fade=np.ones(n);fl=int(.8*SR);fade[-fl:]=np.linspace(1,0,fl);a*=fade
a=a/np.max(np.abs(a))*.85
w=wave.open('/home/user/work/reel/audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype(np.int16).tobytes());w.close()

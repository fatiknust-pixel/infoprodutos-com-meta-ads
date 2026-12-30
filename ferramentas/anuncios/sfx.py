import numpy as np, wave
SR=44100; DUR=18.6
rng=np.random.default_rng(7)
out=np.zeros(int(SR*(DUR+1)))
def env(n,a=0.005,r=None,curve=4):
    t=np.linspace(0,1,n); e=np.exp(-curve*t)
    at=int(SR*a); e[:at]*=np.linspace(0,1,at) if at>0 else 1
    return e
def lp(x,k):  # passa-baixa simples
    y=np.zeros_like(x); a=k
    for i in range(1,len(x)): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y
def sine_sweep(f0,f1,d,shape='exp'):
    n=int(SR*d); t=np.arange(n)/SR
    f=f0*(f1/f0)**(t/d) if shape=='exp' else f0+(f1-f0)*t/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)
def boing(d=0.45):
    n=int(SR*d); t=np.arange(n)/SR
    f=220+260*(t/d)+40*np.sin(2*np.pi*14*t)*np.exp(-3*t)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)+0.3*np.sin(4*np.pi*np.cumsum(f)/SR)
    return s*env(n,0.004,curve=5)*0.45
def thud(big=False):
    d=0.5 if big else 0.32; n=int(SR*d)
    s=sine_sweep(140 if big else 170,45,d)*env(n,0.002,curve=9 if big else 12)
    nz=lp(rng.standard_normal(n),0.08)*env(n,0.001,curve=25)
    return (s*0.9+nz*1.2)*(0.95 if big else 0.6)
def whoosh(d=0.45,up=True,vol=0.35):
    n=int(SR*d); x=rng.standard_normal(n); t=np.linspace(0,1,n)
    k=(0.02+0.25*t) if up else (0.27-0.25*t)
    y=np.zeros(n)
    for i in range(1,n): y[i]=y[i-1]+k[i]*(x[i]-y[i-1])
    e=np.sin(np.pi*t)**1.5
    return y*e*vol*3
def pop(f=600,vol=0.5):
    d=0.12; n=int(SR*d)
    return sine_sweep(f*0.6,f*1.8,d)*env(n,0.001,curve=22)*vol
def chime(base=1320,vol=0.22,d=0.9):
    n=int(SR*d); t=np.arange(n)/SR; s=np.zeros(n)
    for j,m in enumerate([1,1.5,2,2.5,3]):
        st=int(SR*0.045*j); tt=t[:n-st]
        s[st:]+=np.sin(2*np.pi*base*m*tt)*np.exp(-6*tt)*(0.8**j)
    return s*vol
def clack(f=900,vol=0.25):
    d=0.07; n=int(SR*d)
    nz=rng.standard_normal(n); s=np.sin(2*np.pi*f*np.arange(n)/SR)
    return (s*0.6+nz*0.4)*env(n,0.0005,curve=40)*vol
def paper(vol=0.22):
    d=0.25; n=int(SR*d); x=rng.standard_normal(n)
    y=x-np.concatenate([[0],x[:-1]])   # agudo
    return y*np.sin(np.pi*np.linspace(0,1,n))**2*vol*0.5
def party(vol=0.5):
    a=thud()*0.4; b=np.concatenate([np.zeros(int(SR*0.02)),whoosh(0.5,True,0.25)])
    c=np.zeros(int(SR*0.6)); 
    for i in range(14):
        st=int(SR*(0.05+0.03*i+0.02*rng.random())); p=pop(1400+800*rng.random(),0.07)
        c[st:st+len(p)]+=p
    m=max(len(a),len(b),len(c)); s=np.zeros(m); s[:len(a)]+=a; s[:len(b)]+=b; s[:len(c)]+=c
    return s*vol*2
def ding(vol=0.12):
    return chime(2640,vol,0.5)
def add(t,s,pan=0):
    i=int(t*SR); s=s[:max(0,len(out)-i)]; out[i:i+len(s)]+=s

# entrada pulando
add(0.30,whoosh(0.5,True,0.3)); add(0.32,boing())
add(0.55,whoosh(0.5,True,0.3)); add(0.57,boing())
add(0.92,thud()); add(1.17,thud())
# apostila
add(4.2,whoosh(0.55,False,0.45)); add(4.75,thud(True)); add(4.77,chime(1320,0.25))
add(5.0,paper()); add(5.08,paper())
# transições
add(7.82,whoosh(0.3,True,0.3)); add(14.92,whoosh(0.3,True,0.3))
for t in (8.0,9.3,10.6): add(t-0.05,whoosh(0.35,True,0.35)); add(t+0.02,paper(0.15))
for i in range(4): add(8.1+i*0.2+0.12,pop(500+120*i,0.45))
# Theo pulos
for t0 in (12.2,15.2): add(t0+0.16,boing(0.4)); add(t0+0.82,thud())
add(17.9+0.16,boing(0.4))
# selos + confete
add(12.3,party(0.5))
for i in range(3): add(12.4+i*0.25+0.12,pop(700+150*i,0.5))
# título: blocos caindo
for i in range(29):
    if i%2==0: add(14.95+i*0.035+0.18,clack(700+ (i*37)%500,0.22))
add(15.35,thud(True)*0.6); add(15.4,chime(1568,0.25))
# botão
add(15.62,pop(520,0.6)); add(15.65,party(0.45))
t=16.0
while t<18.4: add(t+0.3,ding(0.1)); t+=1.4

out=out[:int(SR*DUR)]
out=np.tanh(out*1.1)*0.85
pcm=(out*32767).astype('<i2')
with wave.open('sfx.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok',len(out)/SR, float(np.abs(out).max()))

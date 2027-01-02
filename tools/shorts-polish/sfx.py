import numpy as np, sys
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; END = 82.55
TOTAL = END + 4.5
out = np.zeros((int(SR*TOTAL)+SR, 2))
rng = np.random.default_rng(7)
db = lambda d: 10 ** (d / 20)

def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)

def whoosh(dur=0.45):
    n = int(SR*dur); t = np.arange(n)/n
    x = rng.standard_normal(n)
    # sweep: mix of a low band and a high band crossfading = rising whoosh
    lo = bp(x, 300, 1500); hi = bp(x, 1500, 7000)
    y = lo*(1-t) + hi*t
    env = np.where(t < 0.75, (t/0.75)**2, (1-(t-0.75)/0.25)**1.5)
    y = y*env; y /= np.abs(y).max()
    pan = np.linspace(-0.6, 0.6, n)                 # moves left -> right
    return np.stack([y*(1-pan)/1.6, y*(1+pan)/1.6], 1)

def impact(dur=1.1):
    n = int(SR*dur); tt = np.arange(n)/SR
    f = 38 + 50*np.exp(-tt*9)                       # pitch drop 88 -> 38 Hz
    boom = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*3.2)
    click = bp(rng.standard_normal(n), 1500, 6000) * np.exp(-tt*60) * 0.5
    y = boom + click; y /= np.abs(y).max()
    return np.stack([y, y], 1)

def riser(dur=2.5):
    n = int(SR*dur); t = np.arange(n)/n
    x = bp(rng.standard_normal(n), 800, 6000)
    tone = np.sin(2*np.pi*np.cumsum(180 + 620*t**2)/SR)*0.35
    y = (x/np.abs(x).max()*0.6 + tone) * t**2.2
    y /= np.abs(y).max()
    return np.stack([y, y], 1)

def place(clip, at, gain_db):
    i = int(at*SR); j = min(len(out), i+len(clip))
    if i < 0: clip = clip[-i:]; i = 0
    out[i:j] += clip[:j-i]*db(gain_db)

cuts = [0.767,2.967,4.367,6.133,8.667,9.667,11.467,13.467,16.667,18.467,23.1,24.033,31.167,32.967,
        36.367,41.933,48.133,50.2,55.967,59.733,63.3,64.167,65.233,66.533,67.933,68.833,69.933,71.4,74.1,78.333]
hits = [0.0, 7.15, 11.55, 17.1, 80.9]
last = -9
for c in cuts:                         # whoosh that peaks on the cut, not on every cut
    if c - last >= 1.6 and all(abs(c-h) > 0.6 for h in hits):
        place(whoosh(), c - 0.34, -23); last = c
for h in hits:
    place(impact(), h, -15 if h in (0.0, 80.9) else -18)
place(riser(), 80.9 - 2.5, -24)
# end card: warm major pad + a soft 'pop' on the subscribe tap
n = int(SR*4.5); tt = np.arange(n)/SR
pad = sum(np.sin(2*np.pi*f*tt)*w for f, w in ((130.81,1),(164.81,.8),(196.0,.8),(261.63,.5),(329.63,.3)))
pad *= np.minimum(1, tt/0.6) * np.minimum(1, (4.5-tt)/1.2)
pad /= np.abs(pad).max()
place(np.stack([pad, pad], 1), END, -17)
m = int(SR*0.12); tp = np.arange(m)/SR
pop = np.sin(2*np.pi*(900-3000*tp)*tp) * np.exp(-tp*45); pop /= np.abs(pop).max()
place(np.stack([pop, pop], 1), END + 2.55, -12)
out = out[:int(SR*TOTAL)]
out = np.clip(out, -1, 1)
wavfile.write(sys.argv[1], SR, (out*32767).astype(np.int16))
print("ok")

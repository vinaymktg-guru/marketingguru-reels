import subprocess, sys, numpy as np, cv2, math
from endcard import logo_layer, endcard_frame, END_DUR
SRC = sys.argv[1]; OUTV = sys.argv[2]
W0, H0 = 478, 850          # decoded (auto-rotated) size
W, H = 1080, 1920
FPS = 30
END = 82.55                # trim the dead tail so the Short loops cleanly

raw = [0.767,2.967,4.367,6.133,8.667,9.667,11.467,13.467,16.667,18.467,18.933,23.1,24.033,
       31.167,32.967,36.367,36.867,41.933,48.133,50.2,55.967,59.733,63.3,64.167,65.233,66.533,
       67.933,68.833,69.933,71.4,74.1,78.333,80.9]
cuts = []
for c in raw:
    if not cuts or c - cuts[-1] > 0.3: cuts.append(c)
hits = [0.0, 7.15, 11.55, 17.1, 80.9]      # hook, the three money reveals, final line

def seg_start(t):
    s = 0.0
    for c in cuts:
        if c <= t: s = c
    return s

def camera(t):
    # slow push-in inside each shot (resets on every cut)
    z = 1.0 + min(0.035, 0.007 * (t - seg_start(t)))
    dx = dy = 0.0
    # snap punch on every cut, easing out over 0.28 s
    for c in cuts:
        p = (t - c) / 0.28
        if 0 <= p < 1: z += 0.045 * (1 - p) ** 3
    # bigger punch + short camera shake on the hits
    for h in hits:
        p = (t - h) / 0.45
        if 0 <= p < 1:
            z += 0.07 * (1 - p) ** 3
            a = 7.0 * (1 - p) ** 2
            dx += a * math.sin(t * 95.0); dy += a * math.cos(t * 83.0)
    return z, dx, dy

dec = subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-t",str(END),"-f","rawvideo","-pix_fmt","bgr24","-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),
                        "-i","-","-vf","unsharp=5:5:0.55:5:5:0.0,eq=contrast=1.04:saturation=1.08",
                        "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",OUTV],
                       stdin=subprocess.PIPE)
fs = W0 * H0 * 3; n = 0
while True:
    b = dec.stdout.read(fs)
    if len(b) < fs: break
    fr = np.frombuffer(b, np.uint8).reshape(H0, W0, 3)
    t = n / FPS
    z, dx, dy = camera(t)
    sx = W / W0
    # affine: scale about centre, then shift (shake given in output pixels)
    s = sx * z
    M = np.array([[s, 0, W/2 - s*W0/2 + dx], [0, s, H/2 - s*H0/2 + dy]], np.float32)
    out = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    out = logo_layer(out)
    enc.stdin.write(out.tobytes()); n += 1; last = out
for k in range(int(END_DUR*FPS)):
    enc.stdin.write(endcard_frame(last, k / FPS).tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("frames", n)

#!/usr/bin/env python3
"""Cinematic score v2 for FARK DEKHO reels + remux onto the existing video (video stream copied).

python3 farkdekho/music2.py <n> [<n> ...]   (or 'all')
Layers: felt piano melody + arpeggio, string pad, staccato string ostinato, taiko-style drums that build,
sub 'boom' on every scene change, noise riser into the finale, major lift + choir pad on the finale, soft outro.
Loudness normalised to about -14 LUFS (Instagram/YouTube level).
"""
import os, sys, subprocess, wave
import numpy as np
from scipy.signal import lfilter, butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fd

SR = 44100
def midi(n): return 440 * 2 ** ((n - 69) / 12)

def lp(x, fc, order=2):
    sos = butter(order, fc / (SR / 2), 'low', output='sos'); return sosfilt(sos, x)
def hp(x, fc, order=2):
    sos = butter(order, fc / (SR / 2), 'high', output='sos'); return sosfilt(sos, x)

def piano_note(f, dur, vel=1.):
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.zeros(n)
    for k, (amp, dec) in enumerate([(1, 2.2), (.45, 3.0), (.22, 4.0), (.12, 5.5), (.06, 7)]):
        fk = f * (k + 1) * (1 + .0004 * (k + 1) ** 2)
        y += amp * np.sin(2 * np.pi * fk * t) * np.exp(-t * dec)
    y *= np.clip(t / .004, 0, 1)
    ham = np.random.default_rng(int(f)).standard_normal(n) * np.exp(-t * 90) * .08
    return (y + ham) * vel

def saw(f, t, det=(-.09, 0, .09)):
    y = 0
    for d in det: y = y + 2 * ((f * 2 ** (d / 12) * t + d) % 1) - 1
    return y / len(det)

def add(out, s, y):
    s = int(s)
    if s >= len(out) or s + len(y) <= 0: return
    if s < 0: y = y[-s:]; s = 0
    e = min(len(out), s + len(y)); out[s:e] += y[:e - s]

def score(ep, seq, total, dur):
    rng = np.random.default_rng(ep['n'] * 7 + 1)
    N = int(dur * SR); t = np.arange(N) / SR
    key = [0, 2, -3, 5, -2, 3][ep['n'] % 6]
    bpm = 78 + (ep['n'] % 3) * 6; spb = 60 / bpm; bar = spb * 4
    fin = seq[-1]['t0']
    # Am  F  C  G   (minor, emotional) ; finale: F  C  G  Am -> lifts (major feel)
    verse = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    lift = [[53, 57, 60], [48, 52, 55], [55, 59, 62], [57, 60, 64]]
    piano = np.zeros(N); pad = np.zeros(N); ost = np.zeros(N); drums = np.zeros(N); bass = np.zeros(N); choir = np.zeros(N); fx = np.zeros(N)
    nb = int(total / bar) + 2
    mel_rng = np.random.default_rng(ep['n'])
    for i in range(nb):
        s0 = i * bar
        if s0 > total + .2: break
        in_fin = s0 >= fin - bar * .5
        chord = [n + key for n in (lift if in_fin else verse)[i % 4]]
        inten = min(1., s0 / max(fin, 1)) if not in_fin else 1.
        # string pad (always), brighter with intensity
        m = (t >= s0) & (t < s0 + bar + .8); tt = t[m] - s0
        env = np.clip(tt / .6, 0, 1) * np.clip((bar + .8 - tt) / .8, 0, 1)
        p = sum(saw(midi(n), tt) for n in chord + [chord[0] - 12])
        pad[m] += p * env * (.5 + .5 * inten)
        # bass
        bass[m] += (np.sin(2 * np.pi * midi(chord[0] - 24) * tt) + .3 * np.sin(4 * np.pi * midi(chord[0] - 24) * tt)) * env * (.5 + .5 * inten)
        # piano arpeggio 8ths
        arp = [0, 1, 2, 1, 3, 2, 1, 2]
        notes = chord + [chord[0] + 12]
        for j in range(8):
            add(piano, (s0 + j * spb / 2) * SR, piano_note(midi(notes[arp[j]] + 12), 1.4, .32 + .1 * (j == 0)))
        # piano melody (from bar 2): stepwise line on chord tones, an octave up
        if i >= 1:
            tones = sorted(set([n + 24 for n in chord] + [chord[0] + 26, chord[1] + 25]))
            rhythm = [(0, 1.5), (1.5, .5), (2, 1), (3, 1)] if i % 2 else [(0, 1), (1, 1), (2, 2)]
            idx = mel_rng.integers(0, len(tones))
            for (bt, ln) in rhythm:
                idx = int(np.clip(idx + mel_rng.choice([-1, 0, 1, 1]), 0, len(tones) - 1))
                add(piano, (s0 + bt * spb) * SR, piano_note(midi(tones[idx]), 2.2 * ln, .55 + .2 * in_fin))
        # staccato string ostinato from scene 2, 16ths in finale
        if i >= 2:
            step = spb / (4 if in_fin else 2)
            k = 0
            while k * step < bar - 1e-6:
                st = s0 + k * step; mm = (t >= st) & (t < st + step * .7); q = t[mm] - st
                f = midi(chord[[0, 2, 1, 2][k % 4]])
                ost[mm] += saw(f, q, (-.05, .05)) * np.exp(-q * 14) * (.55 + .45 * inten)
                k += 1
        # drums: taiko on 1 and 3 from bar 2, every beat when intense, snare/clap on 2&4 in the finale
        if i >= 1:
            for b in range(4):
                if b in (0, 2) or inten > .6:
                    st = s0 + b * spb; n = int(.7 * SR); q = np.arange(n) / SR
                    f = 50 + 90 * np.exp(-q * 18)
                    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-q * 6) + lp(rng.standard_normal(n), 900) * np.exp(-q * 30) * .5
                    add(drums, st * SR, y * (.6 + .4 * inten) * (1.0 if b == 0 else .75))
                if in_fin and b in (1, 3):
                    n = int(.35 * SR); q = np.arange(n) / SR
                    add(drums, (s0 + b * spb) * SR, hp(rng.standard_normal(n), 1200) * np.exp(-q * 22) * .45)
    # sub boom + whoosh on every scene change, riser into the finale
    for b in seq[1:]:
        n = int(2.0 * SR); q = np.arange(n) / SR
        f = 32 + 70 * np.exp(-q * 9)
        add(fx, (b['t0'] - .05) * SR, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-q * 2.2) * 1.0)
    n = int(3.0 * SR); q = np.arange(n) / SR
    riser = lp(hp(rng.standard_normal(n), 1500), 7000) * (q / 3.0) ** 3 * .18
    add(fx, (fin - 3.0) * SR, riser)
    # choir pad on the finale ("aah": saw through formant-ish band filters)
    m = (t >= fin) & (t < total + 3.5); tt = t[m] - fin
    ch = sum(saw(midi(n + key + 12), tt) for n in (60, 64, 67, 72))
    sos1 = butter(2, [650 / (SR / 2), 1100 / (SR / 2)], 'band', output='sos'); sos2 = butter(2, [2300 / (SR / 2), 2900 / (SR / 2)], 'band', output='sos')
    chf = sosfilt(sos1, ch) + .5 * sosfilt(sos2, ch)
    choir[m] += chf * np.clip(tt / 1.2, 0, 1) * np.clip((total + 3.5 - fin - tt) / 2.0, 0, 1)
    # end card: held major chord, piano
    for k, n in enumerate([60, 64, 67, 72]):
        add(piano, (total + .1 + k * .12) * SR, piano_note(midi(n + key), 3.5, .5))
    # mix
    pad = lp(pad, 2400) * .16
    ost = lp(ost, 3500) * .13
    bass = lp(bass, 200) * .32
    choir = choir * .5
    music = piano * .55 + pad + ost + bass + drums * .38 + choir + fx * .5
    # reverb
    n = int(SR * 2.6); ir = np.random.default_rng(3).standard_normal(n) * np.exp(-np.linspace(0, 6, n)); ir = lp(ir, 6000); ir /= np.abs(ir).sum() / 4
    L = 1 << (len(music) + n - 1).bit_length(); wet = np.fft.irfft(np.fft.rfft(music, L) * np.fft.rfft(ir, L), L)[:len(music)]
    music = music * .75 + wet * .35
    # game sfx from v1 (impacts etc.), kept but under the music
    sfx = np.zeros(N)
    for b in seq:
        for kind, tt_ in fd.SFX.get(b['kind'], []):
            add(sfx, (b['t0'] + tt_) * SR, fd.sfx(kind, rng))
    music /= np.abs(music).max() + 1e-9
    out = music * .8 + sfx * .28
    out *= np.clip(t / .25, 0, 1) * np.clip((dur - t) / 1.4, 0, 1)
    out = np.tanh(out * 1.6) / np.tanh(1.6)
    # light stereo width: delay the pad/reverb a little on one side
    d = int(.012 * SR); R = np.concatenate([np.zeros(d), out[:-d]]) * .35 + out * .65
    return np.stack([out, R], 1)

def build(n):
    ep = fd.load_ep(n); seq, total = fd.timeline(ep); dur = total + fd.END_DUR
    slug = 'fd-%02d-%s' % (n, ep['slug']); video = os.path.join(fd.ROOT, 'reels', slug + '.mp4')
    tmp = '/tmp/fd_m2_%02d' % n; os.makedirs(tmp, exist_ok=True)
    au = score(ep, seq, total, dur); a16 = (np.clip(au, -1, 1) * 32767).astype('<i2')
    wav = os.path.join(tmp, 'm.wav')
    with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a16.tobytes())
    out = os.path.join(tmp, slug + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', wav, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.replace(out, video); print(slug, 'ok')

if __name__ == '__main__':
    ns = range(1, 31) if sys.argv[1] == 'all' else [int(x) for x in sys.argv[1:]]
    for n in ns: build(n)

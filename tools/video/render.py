"""Render one unit video from a script module.
python3 render.py scripts/dl_u1.py [--fps 24] [--voice hm_omega]"""
import hashlib, importlib.util, json, os, subprocess, sys, wave
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MODE_EL = '--el' in sys.argv  # use ElevenLabs chapter audio from audio/<key>-c<n>.mp3
if not MODE_EL:
    from tts import say

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, 'kit'); CACHE = os.path.join(HERE, 'cache'); OUT = os.path.join(HERE, 'out')
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SR = 24000
args = sys.argv[1:]
spec_path = args[0]
fps = int(args[args.index('--fps') + 1]) if '--fps' in args else 24
voice = args[args.index('--voice') + 1] if '--voice' in args else 'hm_omega'
speed = float(args[args.index('--speed') + 1]) if '--speed' in args else 1.0

sp = importlib.util.spec_from_file_location('v', spec_path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
V = m.V

def audio(text):
    h = hashlib.sha1(f'{voice}|{speed}|{text}'.encode()).hexdigest()[:16]
    p = os.path.join(CACHE, h + '.wav')
    if not os.path.exists(p):
        s, sr = say(text, voice, speed)
        assert sr == SR
        sf.write(p, s, SR)
    return sf.read(p)[0]

ICON_DIR = os.path.join(KIT, 'node_modules/lucide-static/icons')
def icon_ok(n): return os.path.exists(os.path.join(ICON_DIR, n + '.svg'))

def segs_of(ch):
    out = []
    for s in ch['slides']:
        if s.get('say'): out.append(s['say'])
        for it in s.get('items', []):
            if it.get('say'): out.append(it['say'])
    return out

def split_chapter(path, n):
    """Decode chapter mp3, find the n-1 longest pauses, return n arrays in order."""
    import subprocess as sp
    raw = sp.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    win = int(0.02 * SR); e = np.sqrt(np.convolve(a * a, np.ones(win) / win, mode='same'))
    thr = max(0.01, np.percentile(e, 30) * 1.5); quiet = e < thr
    runs = []; i = 0; L = len(a)
    while i < L:
        if quiet[i]:
            j = i
            while j < L and quiet[j]: j += 1
            if i > 0 and j < L: runs.append((j - i, i, j))
            i = j
        else: i += 1
    cuts = sorted(sorted(runs, reverse=True)[:n - 1], key=lambda r: r[1])
    parts = []; prev = 0
    for _, i, j in cuts:
        mid = (i + j) // 2; parts.append(a[prev:i + int(0.08 * SR)]); prev = max(mid, j - int(0.08 * SR))
    parts.append(a[prev:])
    def trim(x):
        k = np.where(np.abs(x) > 0.01)[0]
        return x[max(0, k[0] - int(0.05 * SR)):k[-1] + int(0.1 * SR)] if len(k) else x
    return [trim(p) for p in parts]

EL = {}
if MODE_EL:
    for ci, ch in enumerate(V['chapters']):
        segs = segs_of(ch)
        parts = split_chapter(os.path.join(HERE, 'audio', f"{V['key']}-c{ci + 1}.mp3"), len(segs))
        assert len(parts) == len(segs), (ci, len(parts), len(segs))
        for tx, p in zip(segs, parts): EL[(ci, tx)] = p
CUR_CH = [0]
_audio_tts = audio
DRY = '--dry' in sys.argv
def audio(text):
    if DRY: return np.zeros(int(len(text) * 0.065 * SR), dtype=np.float32)
    if MODE_EL: return EL[(CUR_CH[0], text)]
    return _audio_tts(text)

pieces = []; t = 0.0; slides = []; chapters = []
def add(arr, gap):
    global t
    pieces.append(arr); t += len(arr) / SR
    pieces.append(np.zeros(int(gap * SR), dtype=np.float32)); t += gap

import re as _re
ASKED = {}
try:
    _notes = json.load(open('/home/claude/work/cur.json'))
    _sid = V['key'].split('-')[0]
    for _s in _notes:
        if _s['id'] == _sid:
            for _p in _s['pages']:
                if _p.get('type') == 'q': ASKED[_p['id']] = int(_p.get('asked') or 0)
except Exception as e:
    print('no notes for asked counts', e)
caps = []
def add_caps(text, t0, dur):
    parts = [p.strip() for p in _re.split(r'(?<=[।.?!,])\s+', text) if p.strip()]
    chunks = []; cur = ''
    for p in parts:
        if cur and len(cur) + len(p) > 75: chunks.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    if cur: chunks.append(cur)
    total_len = sum(len(c) for c in chunks) or 1; tt = t0
    for c in chunks:
        d = dur * len(c) / total_len; caps.append([round(tt, 2), round(tt + d, 2), c]); tt += d
def seg(text, gap):
    global t
    a = audio(text); t0 = t; add(a, gap); add_caps(text, t0, len(a) / SR)
ch_meta = []
for ci, ch in enumerate(V['chapters']):
    CUR_CH[0] = ci
    asked = ch.get('asked') or max([ASKED.get(q, 0) for q in ch.get('q', [])] or [0])
    short = ch.get('short') or ch['title'][:16]
    ch_meta.append(dict(title=ch['title'], short=short, asked=asked))
    first = True
    for s in ch['slides']:
        s = dict(s); s['chap'] = ci
        items = s.get('items', [])
        if s['k'] == 'title':
            s['k'] = 'board'; s['start'] = t + 0.05
            a = audio(s['say']); s['rev'] = [t + 0.05, t + 1.0]; t0 = t; add(a, 0.6); add_caps(s['say'], t0, len(a) / SR)
            s.pop('say', None); slides.append(s); continue
        if first:
            chapters.append([round(t), ch['title'], ch.get('q', [])])
            slides.append(dict(k='chapter', chap=ci, n=ci + 1, h=ch['title'], asked=asked, start=t + 0.05, rev=[t + 0.15]))
            pieces.append(np.zeros(int(2.2 * SR), dtype=np.float32)); t += 2.2
            first = False
        s['start'] = t + 0.05
        rev = [t + 0.05]
        if s['k'] == 'punch':
            a = audio(s['say']); dur = len(a) / SR
            rev = [t + 0.05, t + min(1.5, dur * 0.4)]
            t0 = t; add(a, 0.6); add_caps(s['say'], t0, dur)
        else:
            if s.get('say'): seg(s['say'], 0.35)
            for it in items:
                rev.append(t)
                if it.get('say'): seg(it['say'], 0.4)
                else: pieces.append(np.zeros(int(0.8 * SR), dtype=np.float32)); t += 0.8
            pieces.append(np.zeros(int(0.4 * SR), dtype=np.float32)); t += 0.4
        s['rev'] = rev
        for it in items: it.pop('say', None)
        s.pop('say', None)
        slides.append(s)
total = t + 0.8
pieces.append(np.zeros(int(0.8 * SR), dtype=np.float32))
key = V['key']
wav = os.path.join(OUT, key + '.wav')
sf.write(wav, np.concatenate(pieces).astype(np.float32), SR)
TL = dict(total=total, crumb=V['crumb'].replace('Semcrasher · ', ''), slides=slides, chapters=ch_meta, caps=caps)
print(key, 'duration', round(total, 1), 's', len(slides), 'slides', flush=True)

from playwright.sync_api import sync_playwright
if DRY:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 720})
        pg.goto('file://' + os.path.join(KIT, 'engine.html')); pg.wait_for_timeout(300)
        pg.evaluate('(a)=>build(a)', TL); pg.wait_for_timeout(400)
        for k, s_ in enumerate(slides):
            tt = min(s_['rev'][-1] + 1.0, (slides[k + 1]['start'] - 0.05) if k + 1 < len(slides) else total - 0.1)
            pg.evaluate(f'render({tt})'); pg.screenshot(path=f'/tmp/dry_{k:02d}.png')
        b.close()
    print('dry frames', len(slides)); sys.exit(0)
silent = os.path.join(OUT, key + '-v.mp4')
ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', '-r', str(fps), silent], stdin=subprocess.PIPE)
thumb = None
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 720})
    pg.goto('file://' + os.path.join(KIT, 'engine.html')); pg.wait_for_timeout(300)
    pg.evaluate('(a)=>build(a)', TL); pg.wait_for_timeout(500)
    last_key = None; frame = None; n = int(total * fps)
    for i in range(n):
        tt = i / fps
        k = pg.evaluate(f'render({tt})')
        if k != last_key or frame is None:
            frame = pg.screenshot(type='jpeg', quality=88); last_key = k
        if thumb is None and tt >= 2.0:
            thumb = frame
        ff.stdin.write(frame)
        if i % (fps * 60) == 0: print(' frame', i, '/', n, flush=True)
    b.close()
ff.stdin.close(); ff.wait()
o720 = os.path.join(OUT, key + '-720.mp4'); o480 = os.path.join(OUT, key + '-480.mp4')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', silent, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '80k', '-ar', '24000', '-shortest', '-movflags', '+faststart', o720], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', silent, '-i', wav, '-vf', 'scale=854:480', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-ar', '24000', '-shortest', '-movflags', '+faststart', o480], check=True)
open(os.path.join(OUT, key + '-thumb.jpg'), 'wb').write(thumb)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(OUT, key + '-thumb.jpg'), '-vf', 'scale=640:360', '-quality', '80', os.path.join(OUT, key + '.webp')], check=True)
os.remove(silent)
mm, ss = divmod(int(round(total)), 60)
json.dump(dict(dur=f'{mm}:{ss:02d}', title=V['title'], ch=chapters), open(os.path.join(OUT, key + '.json'), 'w'), ensure_ascii=False)
print('done', key, f'{mm}:{ss:02d}', os.path.getsize(o720) // 1024, 'KB', os.path.getsize(o480) // 1024, 'KB')

"""Print the ElevenLabs prompt text for each chapter of a script: python3 prep.py scripts/dl_u1.py
Segments are separated by a blank line and '...' so render.py --el can split on the pauses."""
import importlib.util, json, sys
sp = importlib.util.spec_from_file_location('v', sys.argv[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
V = m.V; out = []
for ci, ch in enumerate(V['chapters']):
    segs = []
    for s in ch['slides']:
        if s.get('say'): segs.append(s['say'])
        for it in s.get('items', []):
            if it.get('say'): segs.append(it['say'])
    out.append(dict(file=f"audio/{V['key']}-c{ci + 1}.mp3", segments=len(segs), chars=sum(map(len, segs)), text='\n\n[pause]\n\n'.join(segs)))
print(json.dumps(out, ensure_ascii=False, indent=1))

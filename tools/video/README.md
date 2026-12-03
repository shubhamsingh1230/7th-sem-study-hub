# Semcrasher unit videos v2 (Hinglish, ElevenLabs voice)

Style copies the v1 videos: paper / mustard / starfield backgrounds per chapter, corkboard intro with Q cards,
"01 Topic" chapter cards, taped paper sheets and cards, slab-serif headings, chapter tabs top-right, caption box at the bottom
(captions show the Devanagari + English narration).

## Setup (cloud workspace)
    cd tools/video/kit && npm i
    pip install --break-system-packages playwright soundfile numpy && python3 -m playwright install chromium

## Audio
ElevenLabs connector, voice "Guddu – Relatable E-Learning Assistant" (voice_id Fs8OGBlu3XlIh0xtkV2S), model eleven_v3,
generations_count 1, one generation per chapter.

    python3 prep.py scripts/dl_u1.py

prints, per chapter, the target file (audio/<key>-c<n>.mp3) and the text (segments joined by "[pause]").
Generate each chapter, get its full_res_url with creative_get_generations, download it to that file
(needs elevenlabsusercontent.com allowed in claude.ai Settings > Capabilities).

## Render
    python3 render.py scripts/dl_u1.py --el     # splits chapter audio at the pauses, renders 24 fps frames
    python3 render.py scripts/dl_u1.py --dry    # layout check only: /tmp/dry_NN.png

Outputs in out/: <key>-720.mp4, <key>-480.mp4, <key>.webp, <key>.json (dur, title, chapters).
Copy mp4s to v/, webp to vt/, and replace the entry for <key> in the app's video map (const Zs={...} in app.<hash>.js:
{dur, title, ch:[[seconds, title, [qids]]]}), then save the app js under a new hash name and update index.html.

Narration rules: Hindi in Devanagari, English technical terms in Latin script, local examples, light wit.
Total narration for all 15 scripts is about 49,000 characters (~49k ElevenLabs credits with eleven_v3).

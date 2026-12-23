"""Voice for the short: Gemini Charon, no style (style's 1-2 s pauses do not fit a short), one request per paragraph, 0.45 s gaps."""
import sys, os, json, wave, hashlib
sys.path.insert(0, '/home/user/my-project/tools'); import gemini_tts as G
os.makedirs('.gemini_cache', exist_ok=True)
G.STYLES = [('none', '')]
paras = [' '.join(p.split('\n')).strip() for p in open('voice_script.txt', encoding='utf-8').read().strip().split('\n\n')]
pcm, out = b'', []
for i, p in enumerate(paras):
    try: clip, _ = G.synth(p, G.DEFAULT_VOICE, '.gemini_cache')
    except G.QuotaDay as e: print('QUOTA', e); sys.exit(3)
    t0 = len(pcm) / 48000; pcm += clip; out.append({'text': p, 'start': round(t0, 3), 'end': round(len(pcm) / 48000, 3)})
    if i < len(paras) - 1: pcm += b'\0\0' * int(24000 * .45)
w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
json.dump(out, open('voice.paras.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(o['start'], o['end'], round((o['end']-o['start'])/len(o['text'].split()), 2), 's/word', o['text'][:40])
print(len(pcm) / 48000)

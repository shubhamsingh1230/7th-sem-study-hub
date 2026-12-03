import re, numpy as np, soundfile as sf, sys
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer import phonemize
K=None
def kk():
    global K
    if K is None: K=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
    return K
SEG=re.compile(r'([A-Za-z][A-Za-z0-9\-\./+&]*(?:\s+[A-Za-z][A-Za-z0-9\-\./+&]*)*)')
def to_ph(text):
    out=[]
    for part in SEG.split(text):
        if not part.strip(): 
            if part: out.append(' ')
            continue
        lang='en-us' if re.match(r'[A-Za-z]',part) else 'hi'
        ph=phonemize(part,language=lang,backend='espeak',preserve_punctuation=True,with_stress=True,strip=False,njobs=1)
        out.append(ph)
    s=''.join(out)
    return re.sub(r'\s+',' ',s).strip()
def say(text, voice='hm_omega', speed=1.0):
    ph=to_ph(text)
    samples,sr=kk().create(ph,voice=voice,speed=speed,is_phonemes=True)
    return samples,sr
if __name__=='__main__':
    for v in ['hm_omega','hm_psi','hf_alpha','hf_beta']:
        s,sr=say(sys.argv[1],v); sf.write(f'/tmp/t_{v}.wav',s,sr); print(v,len(s)/sr)

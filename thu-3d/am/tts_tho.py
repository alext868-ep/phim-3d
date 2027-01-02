# Tiến trình thợ chạy TRONG venv của bộ đọc (không import gì của dự án):
#   python -I tts_tho.py <piper|vieneu> <viec.json> <thư mục mô hình piper>
import sys, json, os, wave


def piper(giong, viec, thu_muc):
    from piper import PiperVoice, SynthesisConfig
    v = PiperVoice.load(os.path.join(thu_muc, giong + '.onnx'))
    for j in viec:
        cfg = SynthesisConfig(length_scale=float(j.get('toc', 1.0)), noise_scale=0.6, noise_w_scale=0.8)
        with wave.open(j['ra'], 'wb') as w: v.synthesize_wav(j['text'], w, syn_config=cfg)


def vieneu(giong, viec, _):
    from vieneu import Vieneu
    m = Vieneu()
    for j in viec:
        m.save(m.infer(j['text'], voice=giong), j['ra'])


if __name__ == '__main__':
    may, f, d = sys.argv[1], sys.argv[2], sys.argv[3]; J = json.load(open(f, encoding='utf8'))
    {'piper': piper, 'vieneu': vieneu}[may](J['giong'], J['viec'], d)

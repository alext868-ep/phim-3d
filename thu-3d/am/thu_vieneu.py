# (Mac) thử VieNeu-TTS v3 Turbo — Apache-2.0 code + trọng số. Chạy bằng venv riêng ngoài repo:
#   ~/tts-venv/bin/python thu-3d/am/thu_vieneu.py     → ~/tts-thu/*.wav + thu-giong-vieneu.mp3
# API theo README dự án (02/01/2027): Vieneu().list_preset_voices(), .infer(text, voice=...|ref_audio=...), .save(a, f)
import os, subprocess
CAU = [('vl', 'Cha, mẹ… con nhất định sẽ trở về.'), ('cha', 'Thiết Trụ, đời này không được quên ơn chú Tư!'),
       ('me', 'Con ăn thêm bát nữa đi, đường còn xa lắm.'), ('gia', 'Môn nhân Hằng Nhạc, đừng hoảng!'),
       ('dan', 'Đêm ấy, trăng treo trên đỉnh Hằng Nhạc, lạnh như sương.'), ('het', 'Ngươi dám!')]
OUT = os.path.expanduser('~/tts-thu')


def main():
    from vieneu import Vieneu
    os.makedirs(OUT, exist_ok=True); v = Vieneu(); gs = v.list_preset_voices(); print('giọng có sẵn:', gs)
    ds = []
    for g in gs:
        ten = g if isinstance(g, str) else str(g)
        for vai, c in CAU:
            f = os.path.join(OUT, f'{ten}-{vai}.wav'.replace(' ', '_'))
            if not os.path.exists(f): v.save(v.infer(c, voice=g), f)
            ds.append(f)
    lst = os.path.join(OUT, 'ds.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in ds))
    subprocess.run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ar', '44100', '-b:a', '128k', os.path.join(OUT, 'thu-giong-vieneu.mp3')])


if __name__ == '__main__':
    main()

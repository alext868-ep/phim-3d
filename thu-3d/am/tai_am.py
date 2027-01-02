# (Mac, tuỳ chọn) tải thư viện mẫu âm CC0 vào thu-3d/am/kho/ (đã .gitignore; không commit, không chạy script lạ trong đó).
#   python3 am/tai_am.py
# Bộ trộn dùng `am/kho/<tên>.wav` thay tiếng tự tổng hợp cùng tên (vd kho/keng2.wav, kho/buoc-da.wav, kho/phi-kiem.wav).
# Nguồn chỉ nhận CC0/ CC-BY (ghi công vào GIAY-PHEP.md). Đã kiểm 02/01/2027:
#   VCSL (CC0) https://github.com/sgossner/VCSL — Đàn Tranh, gong, mõ, chũm choẹ, trống lớn, timpani, tubular bells
import os, sys, urllib.request, zipfile

KHO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kho')
NGUON = [('vcsl', 'https://github.com/sgossner/VCSL/archive/refs/heads/master.zip', 'CC0 1.0 — Versilian Community Sample Library')]


def main():
    os.makedirs(KHO, exist_ok=True)
    for ten, url, gp in NGUON:
        z = os.path.join(KHO, ten + '.zip'); d = os.path.join(KHO, ten)
        if not os.path.exists(d):
            print('tải', ten, url); urllib.request.urlretrieve(url, z)
            with zipfile.ZipFile(z) as f:
                for m in f.namelist():  # chỉ lấy tệp âm thanh + giấy phép, bỏ mọi thứ khác
                    if m.lower().endswith(('.wav', '.flac', '.txt', '.md')) and '..' not in m: f.extract(m, d)
            os.remove(z)
        print(ten, '→', d, '|', gp)
    print('Chọn mẫu hợp rồi đổi tên thành <tên>.wav trong', KHO, '(tên xem am/tieng.py: tieu_vat)')


if __name__ == '__main__':
    main()

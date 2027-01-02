# Shot MẪU CHUẨN (phim-my-thuat 02/01/2027) — mốc chất lượng mới: máy quay điện ảnh + hậu kỳ + dàn cảnh chiều sâu + tư thế tự nhiên + hiệu ứng HDR.
# Chạy: python shot/mau-chuan/_viet.py  → m01..m04.json + tap.json ; giọng: python giong.py mau-chuan ; Mac dựng: node dung_tap.mjs mau-chuan --w 854 --h 480
import json, os
D = os.path.dirname(os.path.abspath(__file__))
SHOTS = {}

# m01 — TOÀN CẢNH NÚI TIÊN: cẩu máy từ sau lưng lên lộ biển mây (24 mm, tiền cảnh cành lá) → góc thấp uy (28 mm, trời làm nền) → cận nghiêng mặt 85 mm xoá phông
SHOTS['m01'] = {
  "dai": 9.0, "boicanh": "dinh-nui", "gio": "sang", "dienanh": "nui-tien", "gio_nen": 1.6,
  "nv": {"vl": {"ma": "vuong-lam-15t-ao-xam", "hd": [{"hd": "dung", "vi": [2.4, 0.4], "huong": 118, "tay": "sau"}],
                 "nhin": [[0, [60, 14, -32]]], "bieucam": [[6.2, {"relaxed": 0.5}]]}},
  "may": [
    {"t": 0, "kieu": "toan-canh", "nv": "vl", "ong": 24, "goc": 205, "xa": 7.5, "cao": 0.6, "y": -0.28, "khung": -0.2,
     "den": {"cao": 3.6, "xa": 10.5, "goc": 190}, "em": "mem", "tien_canh": {"loai": "la", "ben": "trai", "xa": 1.0}},
    {"t": 3.4, "kieu": "goc-thap", "nv": "vl", "ong": 28, "goc": 35, "xa": 2.4, "tay": 0.4},
    {"t": 5.8, "kieu": "can", "nv": "vl", "ong": 85, "goc": 75, "dof": 1.2, "den": {"ong": 100}, "em": "lin"}
  ],
  "thoai": [{"vai": "vl", "nv": "vl", "at": 6.4, "text": "Hằng Nhạc Phái… ta đến rồi.", "nghi": True}],
  "hu": [{"loai": "hat-linh", "tam": [2.4, 0.2, 0.4], "r": 5, "n": 70, "mau": "vang", "cao": 3.5},
         {"loai": "la-bay", "tam": [2, 1.5, 0], "n": 14}],
  "chu": [{"text": "Hằng Nhạc Phái — núi tiên phía bắc Triệu quốc", "kieu": "goc", "tu": 0.6, "den": 3.2}],
  "hk": {"fade_vao": 0.6},
  "am": {"nen": [["gio", 0.25], ["chim", 0.08]], "nhac": "dang", "nhac_to": 0.45}
}

# m02 — ĐỐI THOẠI OTS CHIỀU TÀ: hai người đứng chéo nhau theo chiều sâu (không dàn hàng ngang); hai-người 35 mm → OTS qua vai Hổ → OTS ngược qua vai Lâm (cùng phía trục 180°) → cận phản ứng 85 mm đẩy máy chậm
SHOTS['m02'] = {
  "dai": 10.5, "boicanh": "hnp-khu", "gio": "chieu", "dienanh": "chieu-ta",
  "nv": {
    "th": {"ma": "truong-ho", "hd": [{"hd": "dung", "vi": [7.0, 0.5], "huong": 62, "tay": "chong-hong"}, {"hd": "dung", "t0": 5.3, "vi": [7.0, 0.5], "huong": 62, "tay": "giai-thich"}],
           "nhin": [[0, "nv:vl"]], "bieucam": [[0, {"happy": 0.35}], [5.3, {"happy": 0.8}]]},
    "vl": {"ma": "vuong-lam-15t-ao-xam", "hd": [{"hd": "dung", "vi": [8.35, 1.3], "huong": -118, "tay": "buong"}, {"hd": "dung", "t0": 7.6, "vi": [8.35, 1.3], "huong": -118, "tay": "om-quyen"}],
           "nhin": [[0, [12, 1.3, -3]], [1.2, "nv:th"]], "bieucam": [[2.8, {"relaxed": 0.4}], [8.0, {"happy": 0.55}]]}
  },
  "may": [
    {"t": 0, "kieu": "hai-nguoi", "nv": "th", "doi": "vl", "ong": 35, "xa": 1.7},
    {"t": 2.6, "kieu": "ots", "nv": "vl", "doi": "th", "ong": 60},
    {"t": 5.2, "kieu": "ots", "nv": "th", "doi": "vl", "ong": 60},
    {"t": 7.5, "kieu": "can", "nv": "vl", "doi": "th", "ong": 85, "den": {"ong": 105}, "em": "lin"}
  ],
  "thoai": [
    {"vai": "th", "nv": "th", "at": 0.4, "text": "Lâm đệ, ngươi thật sự định về nhà à?"},
    {"vai": "vl", "nv": "vl", "at": 2.9, "text": "Ừ. Sắp tới ngày mừng thọ cha ta."},
    {"vai": "th", "nv": "th", "at": 5.4, "text": "Vậy nhớ mang chút đặc sản về cho ta đấy!"},
    {"vai": "vl", "nv": "vl", "at": 8.1, "text": "Nhất định."}
  ],
  "hu": [{"loai": "la-bay", "tam": [8, 1.5, 1], "n": 10}],
  "am": {"nen": [["gio", 0.12], ["chim", 0.06]], "nhac": "em", "nhac_to": 0.35}
}

# m03 — CẬN MẶT ĐÊM TRĂNG: trăng lạnh làm key + viền, đèn cột ấm phía sau; trung 50 mm qua cành lá → cận 85 mm → đặc tả mắt 135 mm, xoá phông mạnh (đèn thành đốm bokeh)
SHOTS['m03'] = {
  "dai": 8.5, "boicanh": "hnp-khu", "gio": "trang-dem", "dienanh": "dem-trang",
  "nv": {"vl": {"ma": "vuong-lam-15t-ao-xam", "hd": [{"hd": "dung", "vi": [9.4, -0.6], "huong": -158, "tay": "buong"}, {"hd": "dung", "t0": 3.6, "vi": [9.4, -0.6], "huong": -158, "tay": "sau"}],
                 "nhin": [[0, [-60, 70, -180]]], "bieucam": [[0, {"relaxed": 0.3}], [5.0, {"sad": 0.35, "relaxed": 0.2}]], "gio_toc": [[0, [0.4, 0.1, 0.3]]]}},
  "may": [
    {"t": 0, "kieu": "trung", "nv": "vl", "ong": 50, "goc": 40, "tien_canh": {"loai": "la", "ben": "phai", "xa": 0.8}, "dof": 0.7},
    {"t": 3.4, "kieu": "can", "nv": "vl", "ong": 85, "goc": 25, "dof": 1.4},
    {"t": 6.0, "kieu": "dac-ta", "nv": "vl", "ong": 135, "goc": 18, "dof": 1.8, "den": {"ong": 150}, "em": "lin"}
  ],
  "thoai": [{"vai": "vl", "nv": "vl", "at": 3.8, "text": "Cha, mẹ… con nhất định không để hai người thất vọng.", "nghi": True}],
  "hu": [{"loai": "dom-sang", "tam": [9.4, 0, -0.6], "r": 5, "n": 40},
         {"loai": "hat-linh", "tam": [9.4, 0.3, -1.5], "r": 4, "n": 50, "mau": "bac", "cao": 3}],
  "hk": {"fade_vao": 0.5, "fade_ra": 0.8},
  "am": {"nen": [["de", 0.2]], "nhac": "buon", "nhac_to": 0.4}
}

# m04 — KHỐI PHÁP THUẬT: chuẩn bị (góc thấp uy, pháp trận mở) → quay vòng kết ấn (vệt tay) → kiếm khí bay (sau lưng) → va chạm tảng đá (quay chậm, loé, sóng méo, đá vụn) → dư âm (cận, áo lắng, bụi trôi)
SHOTS['m04'] = {
  "dai": 8.2, "boicanh": "bai-khao-hach", "gio": "hoang-hon", "dienanh": "tran-dau", "quan_chung": 0,
  "nv": {"tsh": {"ma": "truong-su-huynh", "hd": [
      {"hd": "dung", "vi": [0, 0], "huong": 90, "tay": "mot-tay-sau", "trong_tam": 0},
      {"hd": "dung", "t0": 0.6, "vi": [0, 0], "huong": 90, "tay": "ket-an", "trong_tam": 0},
      {"hd": "dung", "t0": 1.9, "vi": [0, 0], "huong": 90, "tay": "ket-an-1", "trong_tam": 0},
      {"hd": "dung", "t0": 3.2, "vi": [0, 0], "huong": 90, "tay": "vung-tay", "trong_tam": 0, "tron": 0.12},
      {"hd": "dung", "t0": 5.2, "vi": [0, 0], "huong": 90, "tay": "mot-tay-sau"}],
    "nhin": [[0, [7, 0.8, 0.4]]], "bieucam": [[0.6, {"angry": 0.35}], [5.2, {"relaxed": 0.4}]],
    "gio_toc": [[0.8, [0, 1.6, 0]], [3.2, [-1.4, 0.6, 0]], [5.2, [0, 0.2, 0]]]}},
  "may": [
    {"t": 0, "kieu": "goc-thap", "nv": "tsh", "ong": 24, "goc": 28, "xa": 2.3},
    {"t": 1.8, "kieu": "quay-vong", "nv": "tsh", "ong": 35, "goc": 40, "xa": 3.4, "cao": 0.5, "den": {"goc": 125}, "em": "sm"},
    {"t": 3.15, "kieu": "theo-lung", "nv": "tsh", "ong": 32, "goc": 200, "xa": 2.6, "cao": 0.2, "khung": -0.35},
    {"t": 3.85, "vi": [5.2, 0.9, 3.4], "nhin": [7, 0.7, 0.4], "ong": 30, "tay": 1.0},
    {"t": 5.0, "kieu": "can", "nv": "tsh", "ong": 85, "goc": 30, "dof": 1.2, "den": {"ong": 95}, "em": "lin"}
  ],
  "cham": [[4.0, 4.9, 0.35]],
  "thoai": [{"vai": "tsh", "nv": "tsh", "at": 3.05, "text": "Trảm!"}],
  "hu": [
    {"loai": "phap-tran", "nv": "tsh", "co": 1.5, "mau": "lam", "tu": 0.7, "den": 4.6, "xoay": 0.8},
    {"loai": "hao-quang", "nv": "tsh", "mau": "lam", "tu": 0.9, "den": 3.6},
    {"loai": "vet-tay", "nv": "tsh", "bo": "tayP", "tu": 1.95, "den": 3.5, "mau": "lam", "rong": 0.14},
    {"loai": "vong-chem", "tam": [0.5, 1.25, 0], "truc": [0, 0.3, 1], "r": 0.9, "tu": 3.25, "mau": "lam", "rong": 0.25},
    {"loai": "kiem-khi", "a": [0.55, 1.3, -0.1], "b": [7, 0.75, 0.4], "tu": 3.3, "den": 4.05, "mau": "lam", "rong": 0.4, "cong": [0, 0.35, 0.3]},
    {"loai": "va-cham", "vi": [7, 0.75, 0.4], "tu": 4.05, "mau": "lam", "co": 1.2, "tang": 0.75, "n_da": 26},
    {"loai": "hat-linh", "tam": [0, 0, 0], "r": 3, "n": 60, "mau": "lam", "cao": 2.5}
  ],
  "hk": {"va": [[4.14, 0.8]], "rung": [[4.14, 0.35]], "fade_ra": 0.6},
  "am": {"sfx": [["huyen-ao", 0.7, 0.5, 2.5], ["vut-nhanh", 3.25, 0.9], ["keng", 3.3, 0.5], ["no", 4.14, 1.0]], "nhac": "cang", "nhac_to": 0.5}
}

# m05 — MẪU CẦM NẮM (bữa cơm tập 1): mẹ cầm bát + đũa, gắp thức ăn bỏ vào bát Vương Lâm (IK tay tới bát con), cha cầm tẩu đưa lên miệng hút;
#        đồ gắn theo điểm cầm chuẩn (engine/camnam.js), bát luôn ngửa, ngón tay ôm theo kiểu cầm — KHÔNG ghi pos/rot tay
SHOTS['m05'] = {
  "dai": 7.5, "boicanh": "nha-vuong", "gio": "dem", "quan_chung": 0,
  "hu": [{"loai": "vat", "ten": "bat", "vi": [0.05, 0.775, 0.42]}, {"loai": "vat", "ten": "bat", "vi": [-0.15, 0.775, 0.5]}],
  "nv": {
    "cha": {"ma": "cha", "hd": [{"hd": "ngoi", "ghe": [-0.95, 0.42, 0.6], "huong": 90, "tay": "tau-nghi"}, {"hd": "ngoi", "ghe": [-0.95, 0.42, 0.6], "huong": 90, "tay": "tau", "t0": 4.6}],
            "cam": [["tau", "rightHand", {"khoi": 0.3}]], "nhin": [[0, "nv:vl"]]},
    "me": {"ma": "me", "hd": [{"hd": "ngoi", "ghe": [-0.32, 0.42, -0.05], "huong": 0, "tay": "an"}],
           "cam": [["dua", "rightHand"], ["bat", "leftHand"]], "tay_toi": [[1.4, 3.0, "vat:vl:bat", "R", 0.07]],
           "nhin": [[0, "nv:vl"], [1.2, "vat:vl:bat"], [3.2, "nv:vl"]], "bieucam": [[0, {"happy": 0.45}]]},
    "vl": {"ma": "vuong-lam-15t", "hd": [{"hd": "ngoi", "ghe": [0.32, 0.42, -0.05], "huong": 0, "tay": "an"}],
           "cam": [["dua", "rightHand"], ["bat", "leftHand"]], "tay_toi": [[1.0, 3.2, [0.02, 0.86, 0.22], "L", 0]], "nhin": [[0, [0.3, 0.8, 0.5]], [1.0, "nv:me"]], "bieucam": [[3.0, {"happy": 0.6}]]}
  },
  "may": [
    {"t": 0, "vi": [0.1, 1.2, 3.0], "nhin": [0, 0.85, 0.35], "fov": 36, "khung": "giua"},
    {"t": 1.2, "vi": [0.35, 1.35, 1.35], "nhin": [0.1, 0.9, 0.1], "fov": 34, "khung": "giua", "ong_tu_dong": False, "tho": False},
    {"t": 3.3, "kieu": "can", "nv": "vl", "ong": 70, "goc": 15},
    {"t": 4.5, "kieu": "trung", "nv": "cha", "ong": 50, "goc": 40}
  ],
  "thoai": [{"vai": "me", "nv": "me", "at": 0.5, "text": "Ăn đi con. Thêm miếng thịt này."}],
  "am": {"nen": [["de", 0.12], ["lua", 0.1]], "sfx": [["bat-dua", 0.0, 0.35, 6.0]], "nhac": "em", "nhac_to": 0.4}
}

for ma, s in SHOTS.items():
    s["ma"] = ma
    json.dump(s, open(os.path.join(D, ma + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"ma": "mau-chuan", "tieu_de": "Tiên Nghịch — Shot mẫu chuẩn (mốc chất lượng mới)", "shots": list(SHOTS)}, open(os.path.join(D, "tap.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("xong", list(SHOTS))

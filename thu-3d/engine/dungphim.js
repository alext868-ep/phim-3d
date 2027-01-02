// ĐẠO DIỄN DỰNG (phim-dung-phim, 03/01/2027) — công thức nhịp dựng cho MỌI cảnh không phải trận đấu (trận đấu: trandau.js/ phim-canh-danh).
// Thuần JS (không THREE) → chạy được cả trong shot.html lẫn node (dungphim.mjs đo nhịp/ lập kế hoạch tập).
// Luật: .claude/skills/phim-3d/dung-phim.md. Bật theo tập: tap.json "dung_v2": true → dung_tap.mjs tự sinh shot/tap-NN/dung.json (ngữ cảnh liên shot + chuyển cảnh).
// shot.html: S.may = dungPhim(S, LINES, DAI, defs, DP[S.ma]) sau phuThoai. Tắt một shot: "dung": false; giữ nguyên một mốc: "giu": true (hoặc "ly_do": "…").

// độ dài cú (giây) theo loại cảnh [min, max]; mục tiêu = giữa khoảng, có dao động để không đều
export const CONG_THUC = {
  'thoai': [2, 5], 'thoai-cang': [1.5, 3.5], 'thoai-lang': [3, 6.5],
  'thiet-lap': [3, 6], 'lang': [4, 8], 'cang': [1, 2.5], 'hanh-dong': [1.5, 4], 'canh': [2.5, 6], 'danh': [0.3, 2.5],
};
const MUC = { 'thoai': 3.4, 'thoai-cang': 2.3, 'thoai-lang': 4.6, 'thiet-lap': 4.2, 'lang': 5.5, 'cang': 1.8, 'hanh-dong': 2.6, 'canh': 4.2, 'danh': 1.4 };

// mẫu độ dài (giây) khi đặt lại chuỗi cú tự chèn — cố ý lệch nhau, có cú ngắn chen, có cú giữ dài
const MAU_NHIP = { 'thoai': [3.8, 2.2, 4.6, 2.8, 5.2, 1.8], 'thoai-cang': [2.2, 1.4, 3.0, 1.8, 2.6, 1.2], 'thoai-lang': [5.4, 2.6, 4.4, 6.2, 3.2], 'lang': [6.0, 3.4, 5.2], 'canh': [4.6, 2.8, 5.4], 'hanh-dong': [2.6, 1.6, 3.4, 2.0], 'cang': [1.8, 1.1, 2.4, 1.4], 'thiet-lap': [4.2, 3.0] };
// shot chỉ có lời dẫn (vai "dan"/ không người nói) — đoạn minh hoạ; shot tối (đêm/ hang/ mộng cảnh đêm/ lọc tối)
export const laDan = s => { const L = (s.LINES || []).filter(l => l.text); return L.length > 0 && L.every(l => !l.nv || l.vai === 'dan'); };
export const laToi = s => /dem|toi/.test(s.S.gio || '') || /^hang|hang-/.test(s.S.boicanh || '') || /brightness\(0(\.[0-7]\d*)?\)/.test(s.S.hk?.loc || '');
export const HEP =/^hang|hang-|^trong|hoc-|thach-phu|phong|kho|tang-kinh|mat-that|dong-phu|lao/; // bối cảnh hẹp
const hashMa = s => [...String(s || 'x')].reduce((a, c) => a * 31 + c.charCodeAt(0) >>> 0, 7) % 97;
// cảnh không người (dẫn truyện trên núi/ trời/ thành): cú tĩnh > 8 s tách bằng biến thể của chính cú đó — tele vào giữa khung, rồi trôi máy chậm về điểm nhìn (không thêm vật, không đổi hướng nên không chui vào địa hình)
function canhVang(M, DAI, S) {
  if (S.dung === false) return M; const out = [];
  M.forEach((m, i) => { out.push(m); const a = m.t ?? 0, b = M[i + 1]?.t ?? DAI, d = b - a;
    if (d <= 8 || m.giu || m.ly_do || m.den || m.kieu || !Array.isArray(m.vi) || !Array.isArray(m.nhin)) return;
    const n = Math.min(3, Math.round(d / 4.5)); const fov = m.fov || 45; const v = m.vi, q = m.nhin; const gan = (x, u) => x.map((c, k) => +(c + (q[k] - c) * u).toFixed(3));
    const bien = [{ vi: v, nhin: q, fov: +(fov * 0.55).toFixed(1) }, { vi: gan(v, 0.12), nhin: q, fov: +(fov * 0.8).toFixed(1), den: { vi: gan(v, 0.2), nhin: q, fov: +(fov * 0.8).toFixed(1) } }];
    const dd = [0.42, 0.7]; for (let k = 1; k < n; k++) out.push({ ...bien[(k - 1) % 2], t: +(a + d * (n === 2 ? 0.55 : dd[k - 1])).toFixed(2), khung: 'giua', _dung: 'vang' }); });
  return out.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
}
const CO_KIEU = { 'toan-canh': 'rong', 'toan-than': 'toan', 'hai-nguoi': 'toan', 'quay-vong': 'toan', duong: 'toan', trung: 'trung', ots: 'trung', 'goc-thap': 'trung', 'goc-cao': 'trung', 'theo-lung': 'trung', 'qua-vai-diem': 'trung', can: 'can', 'dac-ta': 'dac-ta' };
const CO_CO = { toan: 'toan', 'toan-than': 'toan', trung: 'trung', can: 'can', 'dac-ta': 'dac-ta' };
export const THU_TU_CO = ['dac-ta', 'can', 'trung', 'toan', 'rong'];
const FX_DANH = new Set(['kiem-khi', 'vet-chem', 'vong-chem', 'cu-kiem', 'phi-kiem', 'phi-kiem-la', 'kiem-quang', 'tia-lua', 'va-cham', 'hoa-cau', 'bua-no', 'ban-tay-khi', 'song-xung']);

function viNV(S, id) { // vị trí gần đúng một nhân vật (từ hành động đầu), [x, y ngực, z]
  const d = S.nv?.[id]; if (!d) return null; const a = (d.hd || [])[0] || {}; const v = a.vi || a.ghe || d.vi;
  if (!Array.isArray(v)) return null; const ngoi = /ngoi|quy|toa|nam/.test(a.hd || ''); return v.length === 2 ? [v[0], ngoi ? 0.8 : 1.3, v[1]] : [v[0], (v[1] || 0) + (ngoi ? 0.8 : 1.3), v[2]];
}
function diem(x, S) { if (Array.isArray(x)) return x; if (typeof x === 'string' && x.startsWith('nv:')) return viNV(S, x.split(':')[1]); if (x && x.nv) return viNV(S, x.nv); return null; }
// cỡ cảnh của một mốc: dac-ta | can | trung | toan | rong
export function coCat(m, S) {
  if (!m) return '?'; if (m.co && CO_CO[m.co] && m.kieu !== 'toan-canh') return CO_CO[m.co]; if (m.kieu) return CO_KIEU[m.kieu] || 'trung';
  const fov = m.fov || (m.ong ? 2 * Math.atan(10.125 / m.ong) * 180 / Math.PI : 40);
  let d = null; if (m.vi && !Array.isArray(m.vi) && m.vi.xa != null) d = m.vi.xa;
  else { const a = diem(m.vi, S), b = diem(m.nhin, S); if (a && b) d = Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  if (d == null) return 'trung'; const h = 2 * d * Math.tan(fov * Math.PI / 360); // chiều cao khung hình tại chủ thể (m)
  return h < 0.45 ? 'dac-ta' : h < 1.0 ? 'can' : h < 2.1 ? 'trung' : h < 5 ? 'toan' : 'rong';
}
const CANG = /giết|chết|máu|cứu|chạy|nguy|không thể|sao có thể|to gan|láo|cút|dừng tay|đứng lại|hừ|tự bạo|mau|nhanh lên|ngươi dám/i;
const LANG = /cha |mẹ|phụ thân|mẫu thân|nhớ|lặng|buồn|khóc|lệ|mộ |tiễn|cô độc|năm xưa|ngày trước|tuyết rơi|thở dài|tạm biệt|bảo trọng|con trai/i;
export function laDanh(S) { if (S.toc_do || S.tran || S.may?.tu_dong === 'giao-dau') return true; const nguoi = Object.values(S.nv || {}).filter(d => !d.nen && !d.an).length; // trận cần ≥ 2 người: thiền/ luyện công một người có hạt linh/ va chạm tự sinh không phải trận (T55 s83 bị nhận nhầm → mất cú thiết lập)
  return nguoi >= 2 && ((S.hk?.va || []).length >= 2 || (S.hu || []).filter(h => FX_DANH.has(h.loai)).length >= 2); }
export function loaiCanh(S, LINES) {
  if (S.loai_canh) return S.loai_canh; if (laDanh(S)) return 'danh';
  const L = (LINES || []).filter(l => l.text); const txt = L.map(l => l.text).join(' ');
  const nh = S.am?.nhac || ''; const cang = /cang|chien|hoi|nguy|gap/.test(nh) || (txt.match(/!/g) || []).length >= 2 || CANG.test(txt) || (S.hk?.rung || []).length > 0;
  const lang = /buon|lang|em|nho|tram|im|ai/.test(nh) || LANG.test(txt) || /\.\.\.|…/.test(txt);
  if (L.length) return cang ? 'thoai-cang' : lang ? 'thoai-lang' : 'thoai';
  const dong = Object.values(S.nv || {}).some(d => (d.hd || []).some(a => /di|chay|bay|nhay|kiem|nga/.test(a.hd || '')));
  if (cang) return 'cang'; if (dong) return 'hanh-dong'; if (lang || (S.cham || []).length) return 'lang'; return 'canh';
}

// ---------- các mốc chèn (theo kiểu máy điện ảnh của mayquay.js) ----------
// người thật cỡ thường, đứng trên mặt đất: bỏ quần chúng, pho tượng/ khổng lồ (`co` ≠ 1, `gan`), người đặt trên cao (hồn/ nguyên anh cỡ người vẫn tính) → cú cận/ OTS tự chèn không chui vào vách (lỗi mau-dung s29: cận "tuong" co 24)
const thuong = d => !d.nen && !d.an && !d.gan && !(d.co && Math.abs(d.co - 1) > 0.35); // lượt 17: bỏ điều kiện đứng cao > 2,5 m — người đứng trên vách/ mái vẫn cỡ thường (T58 s48 Đằng Hoá Nguyên cao 6 m bị loại → mất cú thiết lập)
const chinh = defs => Object.keys(defs || {}).filter(id => thuong(defs[id]));
function noiLuc(LINES, t) { return (LINES || []).find(l => l.text && t >= l.at - 0.05 && t < l.at + (l.dur || 2)); }
function cam(defs, id) { return (defs[id]?.cam || []).some(c => /Hand/.test(c[1] || 'rightHand')); }
export const nvCua = m => m ? (m.nv || (m.vi && m.vi.nv) || (typeof m.nhin === 'string' && m.nhin.startsWith('nv:') ? m.nhin.split(':')[1] : m.nhin && m.nhin.nv) || null) : null;
// hướng máy quanh chủ thể (độ, trên mặt đất) — cùng cỡ cùng người nhưng đổi góc ≥ 30° thì không phải cắt nhảy
export function gocMay(m, S) { // {g: độ, he: 'rel' (so với hướng mặt, từ goc) | 'the-gioi' (từ toạ độ)}
  if (!m) return null; if (m._goc) return m._goc; if (m.vi && !Array.isArray(m.vi) && m.vi.goc != null) return { g: m.vi.goc, he: 'rel' }; if (m.kieu && m.goc != null) return { g: m.goc, he: 'rel' };
  const a = Array.isArray(m.vi) ? m.vi : null, b = diem(m.nhin, S) || (nvCua(m) && viNV(S, nvCua(m))); if (!a || !b) return null;
  return { g: Math.atan2(a[0] - b[0], a[2] - b[2]) * 180 / Math.PI, he: 'the-gioi' };
}
export const lechGoc = (x, y) => Math.abs(((x - y) % 360 + 540) % 360 - 180);
export const doiGoc = (ga, gb) => !!ga && !!gb && ga.he === gb.he && lechGoc(ga.g, gb.g) >= 30; // chắc chắn đã đổi góc ≥ 30°
export const giongCu = (a, b, S) => !!a && !!b && (a._co ?? coCat(a, S)) === (b._co ?? coCat(b, S)) && nvCua(a) === nvCua(b) && !doiGoc(gocMay(a, S), gocMay(b, S)); // cắt nhảy: cùng cỡ + cùng người + không đổi góc rõ
// loại cảnh sau khi nới theo nhịp của đoạn (dùng chung cho dungPhim và bảng kiểm)
export function loaiTheoNhip(loai, nhip) {
  if (nhip === 'lang') return loai === 'thoai' || loai === 'thoai-cang' ? 'thoai-lang' : loai === 'canh' || loai === 'hanh-dong' ? 'lang' : loai;
  if (nhip === 'don') return loai === 'thoai' || loai === 'thoai-lang' ? 'thoai-cang' : loai === 'canh' ? 'hanh-dong' : loai;
  return loai;
}
function chonMoc(loai, t, ctx) { // chọn cú chèn khác cỡ/ người với cú trước VÀ cú sau; luân phiên OTS ↔ cận ↔ phản ứng ↔ chi tiết ↔ hai người
  const { defs, LINES, truoc, sau, lan, S } = ctx; const noiDuoc = new Set((LINES || []).map(l => l.nv)); const C = chinh(defs).sort((a, b) => noiDuoc.has(b) - noiDuoc.has(a)); // người có thoại trước (người nghe thật), xác/ tượng sau
  const l = noiLuc(LINES, t); const ben = ctx.ben ?? 1;
  const noi = l && C.includes(l.nv) ? l.nv : null; const nghe = C.find(id => id !== noi) || null; const mot = C[0];
  const ung = [];
  if (noi && nghe) ung.push({ kieu: 'ots', nv: noi, doi: nghe, ben }, { kieu: 'can', nv: nghe, doi: noi, ong: 85, ben }, { kieu: 'can', nv: noi, doi: nghe, ong: 85, ben }, { kieu: 'hai-nguoi', nv: nghe, doi: noi, ben });
  else if (noi) ung.push({ kieu: 'can', nv: noi, ong: 85, goc: 30 }, { kieu: 'trung', nv: noi, ong: 50, goc: -35 });
  else if (nghe && C.length >= 2) ung.push({ kieu: 'can', nv: C[lan % 2], ong: 85, goc: 25 }, { kieu: 'hai-nguoi', nv: C[0], doi: C[1], ben }, { kieu: 'ots', nv: C[1], doi: C[0], ben });
  else if (mot) ung.push({ kieu: 'can', nv: mot, ong: 85, goc: 28 }, { kieu: 'trung', nv: mot, ong: 50, goc: -30 }, { kieu: 'theo-lung', nv: mot });
  if (!ung.length) return null;
  { const ai0 = noi || mot; if (ai0) ung.push({ kieu: 'toan-than', nv: ai0, ong: 28, goc: 40 }, { kieu: 'goc-thap', nv: ai0, ong: 28 }, { kieu: 'dac-ta', nv: ai0, ong: 100, goc: 20 }); } // dự phòng khi mọi phương án trùng cú trước/ sau (T56 s04 cắt nhảy qua biên vì hết phương án)
  if (ctx.phan_ung && noi && nghe) ung.unshift({ kieu: 'can', nv: nghe, doi: noi, ong: 85, ben }); // nhịp ngắn = phản ứng người nghe (L-cut)
  // chi tiết (insert): tay đang cầm đồ / đặc tả mắt ở câu mạnh, cảnh lắng
  const ai = noi || mot; if (ai && cam(defs, ai) && lan % 3 === 1) ung.unshift({ kieu: 'dac-ta', nv: ai, bo: 'tayP', ong: 100, goc: 35, co: 'dac-ta', _ct: 'tay' });
  if (ai && l && /[!?]/.test(l.text) && lan % 2 === 0 && /cang|lang/.test(loai)) ung.unshift({ kieu: 'dac-ta', nv: ai, ong: 135, goc: 20, _ct: 'mat' });
  if (ai && loai === 'lang' && lan % 2 === 1) ung.unshift({ kieu: 'goc-cao', nv: ai }, { kieu: 'toan-canh', nv: ai, goc: 150, xa: 9, cao: 3.2, ong: 28, den: { xa: 10 }, em: 'lin' });
  // không gian hẹp (hang, nội thất, hốc cây…): người viết đặt máy sát 0,4–0,8 m; cận 85 mm mặc định lùi ~2,6 m → đâm vách, bị lớp soát bỏ (T54 hang-da: 16/20 cú). Cận/ đặc tả → ống ngắn, máy gần; toàn thân/ hai người thu khoảng cách
  if (HEP.test(S.boicanh || '')) for (const m of ung) { if (m.kieu === 'can') Object.assign(m, { ong: 45, xa: 1.0 }); else if (m.kieu === 'dac-ta') Object.assign(m, { ong: 60, xa: 0.6 }); else if (m.kieu === 'toan-than') Object.assign(m, { ong: 24, xa: 2.2 }); else if (m.kieu === 'hai-nguoi') m.xa = 1.1; else if (m.kieu === 'goc-cao' || m.kieu === 'toan-canh') m.kieu = 'x'; }
  const hop = ung.filter(m => m.kieu !== 'x');
  return hop.find(m => !giongCu(m, truoc, S) && !giongCu(m, sau, S) && (!truoc || m.kieu + m.nv !== truoc.kieu + nvCua(truoc))) || hop.find(m => !giongCu(m, truoc, S) && !giongCu(m, sau, S)) || null;
}

// ---------- dựng một shot ----------
// ctx (từ dung.json, do dungphim.mjs lập): {dau_canh, truoc:{co,kieu,nv}, loai, bat}
export function dungPhim(S, LINES, DAI, defs, ctx = {}) {
  const M0 = S.may; if (!Array.isArray(M0) || !M0.length || S.dung === false || ctx.bat === false) return M0;
  let loai = ctx.loai || loaiCanh(S, LINES); if (loai === 'danh') return M0; // trận đấu: phim-canh-danh
  // nhịp theo vị trí trong đường cong cả tập (dungphim.mjs lập): cảnh 'lang' giữ lâu, cảnh 'don' cắt dồn
  loai = loaiTheoNhip(loai, ctx.nhip);
  const [mn, mx] = CONG_THUC[loai] || [2.5, 6]; const muc = MUC[loai] || 4;
  const M = M0.map(m => ({ ...m, ...(m.tay === 0.15 && m.kieu && !m._tu ? { _tu: 1 } : {}) })).sort((a, b) => (a.t ?? 0) - (b.t ?? 0)); const C = chinh(defs);
  if (!C.length) return canhVang(M, DAI, S); // cảnh không người (núi, trời, dẫn truyện): chỉ tách cú tĩnh quá dài bằng tele/ trôi máy
  const out = []; let lan = 0; const ben = M.find(m => m.ben != null)?.ben ?? 1;
  // (1) thiết lập không gian: shot mở cảnh mới mà cú đầu là cận/ trung → chèn toàn cảnh đầu shot (2–2,6 s)
  const dau0 = M[0]; const t1 = M[1]?.t ?? DAI;
  if (ctx.dau_canh && !ctx.co_thiet_lap && ['can', 'dac-ta', 'trung'].includes(coCat(dau0, S)) && !dau0.giu && DAI >= 2 && t1 >= 2.0 && !M.slice(0, 3).some(m => ['toan', 'rong'].includes(coCat(m, S)))) {
    const trong = /^trong|dien|hang|phong|kho|hoc-cay|thach-phu|tang-kinh|hoc-/.test(S.boicanh || ''); // nội thất: toàn thân góc rộng, không lùi máy ra ngoài tường
    const a = C[0], b = C[1];
    out.push(trong ? { t: 0, kieu: 'toan-than', nv: a, ...(b ? { doi: b } : {}), ong: 24, goc: 40, xa: 4.6, cao: 0.9, ben, _dung: 'thiet-lap' }
      : { t: 0, kieu: 'toan-canh', nv: a, ...(b ? { doi: b } : {}), goc: 40, xa: 10, cao: 3.2, ong: 24, den: { xa: 9 }, em: 'mem', ben, _dung: 'thiet-lap' });
    if (t1 >= 4.2) M[0] = { ...dau0, t: +(Math.min(2.6, t1 - 1.6)).toFixed(2) }; // cú gốc lùi ra sau toàn cảnh
    else { out[out.length - 1]._thay = { ...M.shift() }; } // cú đầu ngắn: toàn cảnh thay luôn cú đó (giữ nguyên các điểm cắt); _thay = cú người viết, shot.html trả lại nếu toàn cảnh bị bỏ (T54 s40 từng hết máy)
  }
  // (2) cú tĩnh quá dài theo loại cảnh → tách tại chỗ có nghĩa (J-cut: vào người nói sau khi tiếng đã vang 0,4–0,6 s; L-cut: sang người nghe 0,4 s trước hết câu)
  const all = out.concat(M);
  const res = [];
  all.forEach((m, i) => {
    res.push(m); const a = m.t ?? 0, b = all[i + 1]?.t ?? DAI, len = b - a;
    const dong = !!(m.den || m.duong || m.kieu === 'quay-vong'); const gh = (dong ? 1.5 : 1) * mx;
    if (len <= gh || m.giu || m.ly_do || m.phu === false || m._dung === 'thiet-lap') return;
    const n = Math.max(2, Math.round(len / muc)); const diemCat = [];
    for (const l of LINES || []) { if (!l.text) continue; const e = l.at + (l.dur || 2);
      if (l.at > a + mn && l.at < b - mn) diemCat.push({ t: l.at + 0.45 + 0.15 * (diemCat.length % 2), w: 2, kieu: 'J' });
      if (e - 0.4 > a + mn && e - 0.4 < b - mn && (l.dur || 2) > 2.2) diemCat.push({ t: e - 0.4, w: 1, kieu: 'L' }); }
    let cur = a; let truoc = m; const them = [];
    for (let k = 1; k < n; k++) {
      const muon = a + (len * k) / n + (k % 2 ? 0.35 : -0.3); // mục tiêu có lệch → không đều
      const c = diemCat.filter(x => x.t > cur + mn && x.t < b - mn && Math.abs(x.t - muon) < muc * 0.55).sort((x, y) => Math.abs(x.t - muon) / x.w - Math.abs(y.t - muon) / y.w)[0];
      const tc = c ? c.t : muon; if (tc < cur + mn || tc > b - mn) continue;
      // cú chèn xen với trở về cú gốc (master): A – chèn – A – chèn…
      const ve = k % 2 === 0 && !dong;
      const moc = ve ? { ...m, den: undefined, t: tc, _dung: 've' } : chonMoc(loai, tc + 0.05, { defs, LINES, truoc, sau: all[i + 1], lan, S, ben, phan_ung: lan++ % 2 === 0 }); // chèn đầu = phản ứng người nghe, sau đó góc khác người nói
      if (!moc) continue; moc.t = +tc.toFixed(2); if (!ve) { moc._dung = c ? c.kieu + '-cut' : 'tach'; moc.tay = moc.tay ?? 0.12; }
      them.push(moc); truoc = moc; cur = tc;
    }
    res.push(...them);
  });
  // (2b) NHỊP LẠI chuỗi cú tự chèn (phuThoai/ phuMay cắt đều 3,5 s cận ↔ trung — T53 s14/ s54/ s72): ≥ 3 cú tự chèn liền nhau → đặt lại mốc theo mẫu độ dài không đều của loại cảnh, xen cú khác cỡ (toàn thân, đặc tả, theo lưng)
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  for (let i = 0; i < res.length; i++) { if (!res[i]._tu || res[i]._dung) continue; let j = i; while (j + 1 < res.length && res[j + 1]._tu && !res[j + 1]._dung) j++;
    if (j - i < 2) { i = j; continue; }
    const a = res[i].t ?? 0, b = res[j + 1]?.t ?? DAI, pat = MAU_NHIP[loai] || MAU_NHIP.thoai; const goc = res.slice(i, j + 1); const moi = []; let t = a, k = hashMa(S.ma);
    while (b - t > mn + 0.2) { const src = goc[moi.length % goc.length]; let m = { ...src, t: +t.toFixed(2) };
      if (moi.length % 3 === 2) { const nv = nvCua(src); const them = [{ kieu: 'toan-than', nv, ong: 35, goc: 40 }, { kieu: 'dac-ta', nv, ong: 135, goc: 18 }, { kieu: 'theo-lung', nv }, { kieu: 'goc-thap', nv, ong: 28 }].filter(x => x.nv && !giongCu(x, moi[moi.length - 1], S));
        if (them.length) m = { ...them[k % them.length], t: m.t, tay: 0.12, _tu: 1, _dung: 'nhip-lai' }; } // _dung → shot.html soát trống/ chắn
      if (moi.length && giongCu(m, moi[moi.length - 1], S)) m = { ...goc[(moi.length + 1) % goc.length], t: m.t }; moi.push(m);
      const d = pat[k++ % pat.length]; t += d; if (b - t < mn) break; } // cú cuối chuỗi ôm nốt phần dư
    res.splice(i, j - i + 1, ...moi); i += moi.length - 1; }
  // (3) không 2 cú liền cùng cỡ + cùng người + gần cùng góc (cắt nhảy) — kể cả cú đầu shot so với cú cuối shot trước, kể cả cú người viết (lượt 4: T52 s40); giữ cú có "giu"/ máy đang chạy tiếp
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  for (let i = 0; i < res.length; i++) {
    const p = i ? res[i - 1] : (ctx.truoc || null), m = res[i]; if (!p || (i === 0 && !ctx.sua_dau)) continue;
    if (m.giu || m.ly_do || m._dung === 've' || (p.den && !m._dung && !m._tu)) continue;
    if (giongCu(m, p, S)) { const thay = chonMoc(loai, (m.t ?? 0) + 0.05, { defs, LINES, truoc: p, sau: res[i + 1], lan: lan++, S, ben }); if (thay) res[i] = { ...thay, t: m.t, tay: 0.12, _dung: (m._dung || 'tu') + '+doi-co' }; }
  }
  // (3c) K14 — CHUỖI CẬN dài (review T54 3:00–5:10: toàn cận/ đặc tả VL ngồi thiền qua nhiều shot): cộng dồn thời lượng cú cận/ đặc tả liền nhau (kể cả shot trước, ctx.can_lien);
  //      quá 14 s mà cú đang xét đủ dài → chèn giữa cú một cú GIÃN luân phiên: toàn thân/ góc cao (thấy không gian), đặc tả tay (ấn/ hạt), đan điền — hết chuỗi mặt cùng cỡ
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  { let r = ctx.can_lien || 0, k = 0; const hep = HEP.test(S.boicanh || '');
    for (let i = 0; i < res.length; i++) { const m = res[i], a = m.t ?? 0, b = res[i + 1]?.t ?? DAI, d = b - a; const co = m._co ?? coCat(m, S);
      if ((co !== 'can' && co !== 'dac-ta') || m._dung === 'gian') { r = 0; continue; }
      if (r + d > 14 && d >= 2.6 && !m.giu && !m.ly_do) { const nv = nvCua(m) && C.includes(nvCua(m)) ? nvCua(m) : C[0];
        const gian = [hep ? { kieu: 'toan-than', nv, ong: 24, xa: 2.2, goc: 35 } : { kieu: 'goc-cao', nv, ong: 35 }, { kieu: 'dac-ta', nv, bo: 'tayP', ong: 60, xa: 0.6, goc: 30, co: 'dac-ta' },
          hep ? { kieu: 'toan-than', nv, ong: 24, xa: 2.0, goc: -40 } : { kieu: 'toan-than', nv, ong: 28, goc: -40 }, { kieu: 'dac-ta', nv, bo: 'hong', ong: 60, xa: 0.7, goc: 20, co: 'dac-ta' }];
        const tc = +(a + Math.min(d * 0.55, 2.6)).toFixed(2); res.splice(i + 1, 0, { ...gian[k++ % gian.length], t: tc, tay: 0.1, _dung: 'gian' }); r = 0; i++; continue; }
      r += d; } }
  // (4) PHÁ ĐỀU (lỗi chính của tập 44–50: 60% số cú nằm trong 3–5 s, "3 cú liền cùng độ dài" ×30–40/tập):
  //   khi cú đang xét dài gần bằng 2 cú trước (±0,6 s, tính cả cú cuối shot trước từ ctx.d_truoc):
  //   cảnh lắng → GỘP với cú sau thành một nhịp giữ dài (thở, 5–7,5 s); còn lại → TÁCH thành dài + ngắn (chèn phản ứng/ chi tiết 1,1–1,6 s, thường là L-cut sang người nghe).
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  { const lang = /lang/.test(loai), cang = /cang/.test(loai); let i = 0, doi = 0; const hist = (ctx.d_truoc || []).slice(-2);
    while (i < res.length) {
      const a = res[i].t ?? 0, b = res[i + 1]?.t ?? DAI, d = b - a; const [p2, p1] = hist.length >= 2 ? hist.slice(-2) : [null, null];
      const deu = p1 != null && Math.max(d, p1, p2) - Math.min(d, p1, p2) <= 0.6 && d >= 1.5;
      const ngan = lang && d < mn + 0.4 && i + 1 < res.length; // cảnh lắng mà cú quá ngắn → kéo dài (gộp)
      if ((deu || ngan) && !res[i].giu && !res[i].ly_do) {
        const n = res[i + 1]; const c = (res[i + 2]?.t ?? DAI) - (n?.t ?? DAI);
        const dauCau = n && (LINES || []).some(l => l.text && Math.abs(l.at - (n.t ?? 0)) < 0.35 && l.nv !== res[i].nv); // cú sau mở câu của người khác: đừng gộp
        const gop = lang || (!cang && doi++ % 2 === 1); // thoại thường: xen kẽ gộp (giữ dài) và tách (dài + ngắn) → nhịp có biên độ, TB không đổi
        if (gop && n && !n.giu && !n.den && n._dung !== 'gian' && !dauCau && d + c <= (lang ? 7.5 : 6.5) && !giongCu(res[i], res[i + 2], S)) { res.splice(i + 1, 1); continue; } // gộp → xét lại cú dài mới; không gộp nếu thành cắt nhảy với cú sau nữa (T52 s40)
        // cảnh lắng mà cú sau là người kia mở câu: giữ cả hai trong một cú hai người (two-shot) thay vì cắt qua lại
        if (lang && dauCau && n && !n.giu && !n.den && n._dung !== 'gian' && C.length >= 2 && d + c <= 7.5 && !['toan', 'rong'].includes(coCat(res[i], S))) {
          const x = res[i].nv && C.includes(res[i].nv) ? res[i].nv : C[0]; const doiNV = C.find(id => id !== x);
          res[i] = { t: res[i].t ?? 0, kieu: 'hai-nguoi', nv: doiNV, doi: x, ben, tay: 0.1, _dung: 'giu-hai-nguoi' }; res.splice(i + 1, 1); hist.push(d + c); i++; continue; }
        if (deu && d >= 2.6) { const ngan = Math.min(1.6, Math.max(1.1, d * 0.38)); let tc = b - ngan;
          const l = (LINES || []).find(x => x.text && Math.abs(x.at + (x.dur || 2) - 0.4 - tc) < 0.7); if (l) tc = Math.min(b - 1.1, Math.max(a + 1.3, l.at + (l.dur || 2) - 0.4)); // L-cut
          const moc = chonMoc(loai, tc + 0.05, { defs, LINES, truoc: res[i], sau: res[i + 1], lan: lan++, S, ben, phan_ung: true });
          if (moc && tc - a >= 1.3 && b - tc >= 1.0) { res.splice(i + 1, 0, { ...moc, t: +tc.toFixed(2), tay: moc.tay ?? 0.12, _dung: l ? 'L-cut' : 'pha-deu' }); hist.push(tc - a); i++; hist.push(b - tc); i++; continue; }
        }
      }
      hist.push(d); i++;
    } }
  // (4a) NHỊP THỞ SAU CÂU NẶNG (dien-anh.md §7, lượt 15): câu có ! ? … hoặc từ căng/ lắng vừa dứt mà cú tự chèn/ tự chia cắt ngay (< 0,6 s) → dời điểm cắt ra 0,9 s sau khi dứt câu (giữ phản ứng), nếu còn chỗ; cú người viết giữ nguyên
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  for (const l of LINES || []) { if (!l.text || !(/[!?…]|\.\.\./.test(l.text) || CANG.test(l.text) || LANG.test(l.text))) continue; const e = l.at + (l.dur || 2);
    for (let i = 1; i < res.length; i++) { const m = res[i], t = m.t ?? 0; if (!(m._tu || m._dung) || m.giu || t <= e - 0.2 || t >= e + 0.6) continue;
      const nt = e + 0.9, sau = res[i + 1]?.t ?? DAI; const sauCau = (LINES || []).find(x => x.text && x.at > e - 0.05 && x.at < nt + 0.3); // câu kế bắt đầu ngay thì không giữ (đối đáp dồn)
      if (!sauCau && sau - nt >= 1.0 && nt - (res[i - 1].t ?? 0) <= 7.5) m.t = +nt.toFixed(2); } } // không kéo cú trước quá 7,5 s (T53 s71 từng thành 8,1 s)
  // (4b) nhịp thở cuối cảnh: shot cuối một cảnh (trước chuyển cảnh) giữ cú cuối ≥ 3,5 s — dư âm trước khi sang cảnh khác
  if (ctx.cuoi_canh && res.length >= 2 && !/cang/.test(loai)) { const k = res.length - 1; const dk = DAI - (res[k].t ?? 0);
    if (dk < 3.5 && !res[k].giu && res[k]._dung !== 'gian' && DAI - (res[k - 1].t ?? 0) <= 7.5 && (res[k]._dung || !(LINES || []).some(l => l.text && Math.abs(l.at - (res[k].t ?? 0)) < 0.35))) res.splice(k, 1); }
  // (5) J-cut cho cú tự chia thoại (phuMay/ phuThoai cắt đúng lúc câu bắt đầu → đều như máy): cú thứ 2, 4… vào người nói trễ 0,45 s (tiếng đi trước hình)
  let j = 0; for (let i = 1; i < res.length; i++) { const m = res[i]; if (!m._tu || m._dung) continue; const l = (LINES || []).find(x => x.text && Math.abs(x.at - 0.12 - (m.t ?? 0)) < 0.05 && x.nv === m.nv);
    if (l && j++ % 2 === 1) { const nt = (m.t ?? 0) + 0.55, nx = res[i + 1]?.t ?? DAI; if (nx - nt > mn && nt - (res[i - 1].t ?? 0) > mn) { m.t = +nt.toFixed(2); m._dung = 'J-cut'; } } }
  // (5b) LƯỚI CUỐI: sau mọi bước gộp/ tách/ nhịp lại, cú tĩnh có thoại > 7,5 s (không giu/ ly_do) → tách đôi bằng cú phản ứng/ góc khác (T53 s71 còn 8,1 s)
  res.sort((x, y) => (x.t ?? 0) - (y.t ?? 0));
  for (let i = 0; i < res.length; i++) { const m = res[i], a = m.t ?? 0, b = res[i + 1]?.t ?? DAI; if (b - a <= 7.5 || m.giu || m.ly_do || m.den || m.duong || m.kieu === 'quay-vong') continue;
    if (!(LINES || []).some(l => l.text && l.at < b && l.at + (l.dur || 2) > a)) continue; const tc = +(a + (b - a) * 0.52).toFixed(2);
    const moc = chonMoc(loai, tc + 0.05, { defs, LINES, truoc: m, sau: res[i + 1], lan: lan++, S, ben, phan_ung: true }); if (moc) { res.splice(i + 1, 0, { ...moc, t: tc, tay: 0.1, _dung: 'luoi' }); i++; } }
  // (6) cú do dựng tự chèn/ tự chia: ống ≤ 70 mm cận, ≤ 100 mm đặc tả (máy gần hơn, nền ít nhoè). KHÔNG ghi dof — theo mặc định kiểu máy của phim-my-thuat (0f26d40 hạ xoá phông: cận 0,35, trung/ toàn 0, trần 0,45)
  const NHOE = { can: [70, 0.45], 'dac-ta': [100, 0.6], ots: [null, 0.45], trung: [null, 0.3], 'hai-nguoi': [null, 0.25], 'toan-than': [null, 0.15], 'theo-lung': [null, 0.25], 'goc-thap': [null, 0.3] };
  for (const m of res) { if (!(m._dung || m._tu) || m._dung === 've' || !NHOE[m.kieu]) continue; const [o] = NHOE[m.kieu]; if (o && (m.ong ?? 999) > o) m.ong = o; }
  return res.filter((m, i) => i === 0 || (m.t ?? 0) - (res[i - 1].t ?? 0) > 0.3 || m.t === res[i - 1].t + 0.001);
}

// ---------- đường cong nhịp cả tập: gán mỗi CẢNH một nhịp ----------
// mở (15% đầu) dồn = móc câu · cảnh căng nhất ở 50–92% = cao trào dồn · cảnh ngay sau cao trào + các cảnh êm nhất (1/3 dưới) = lắng · còn lại thường.
// shots: [{S, DAI, loai}] theo thứ tự → [{nhip, dau_canh, cuoi_canh}]
// Cảnh dài > 100 s (hội thoại 5–7 phút trong hang/ điện) được chia thành ĐOẠN ~50–70 s ở biên shot (ưu tiên chỗ đổi loại cảnh) → đường cong có cả bên trong cảnh.
const DIEM_CANG = { danh: 3, 'thoai-cang': 2, cang: 2, 'hanh-dong': 1.5, thoai: 1, canh: 0.8, 'thiet-lap': 0.8, 'thoai-lang': 0.3, lang: 0.3 };
export function nhipCanh(shots) {
  const dau = shots.map((s, i) => i === 0 || s.S.boicanh !== shots[i - 1].S.boicanh || s.S.gio !== shots[i - 1].S.gio);
  const canh = []; shots.forEach((s, i) => { if (dau[i]) canh.push({ tu: i, den: i, d: 0 }); const c = canh[canh.length - 1]; c.den = i; c.d += s.DAI; });
  const doan = []; for (const c of canh) { let a = c.tu, d = 0;
    for (let i = c.tu; i <= c.den; i++) { d += shots[i].DAI; const con = shots.slice(i + 1, c.den + 1).reduce((x, s) => x + s.DAI, 0);
      const doiLoai = i < c.den && shots[i + 1].loai !== shots[i].loai;
      if (i === c.den || (c.d > 100 && con >= 35 && (d >= 70 || (d >= 50 && doiLoai)))) { doan.push({ tu: a, den: i, d, diem: shots.slice(a, i + 1).reduce((x, s) => x + (DIEM_CANG[s.loai] ?? 1) * s.DAI, 0) }); a = i + 1; d = 0; } } }
  const tong = doan.reduce((a, c) => a + c.d, 0); let t = 0; for (const c of doan) { c.t = t; t += c.d; c.cang = c.diem / Math.max(1, c.d); }
  const xep = doan.filter(c => c.d >= 15).map(c => c.cang).sort((a, b) => a - b); const nguong = xep[Math.floor(xep.length / 3)] ?? 0;
  const dinh = doan.filter(c => c.t + c.d / 2 > tong * 0.5 && c.t + c.d / 2 < tong * 0.92).sort((a, b) => b.cang - a.cang)[0];
  doan.forEach((c, k) => { c.nhip = 'thuong';
    if (c.t < tong * 0.15 && !shots.slice(c.tu, c.den + 1).every(s => /sepia|grayscale/.test(s.S.hk?.loc || ''))) c.nhip = 'don'; // "Tập trước" toàn sepia thì không tính
    else if (c === dinh) c.nhip = 'don';
    else if (dinh && doan[k - 1] === dinh) c.nhip = 'lang';
    else if (c.cang <= nguong && c.d >= 15) c.nhip = 'lang'; });
  const out = shots.map((s, i) => ({ dau_canh: dau[i], cuoi_canh: i === shots.length - 1 || dau[i + 1] }));
  for (const c of doan) for (let i = c.tu; i <= c.den; i++) out[i].nhip = c.nhip;
  return out;
}

// ---------- bảng kiểm nhịp (cả tập) ----------
// cuts: [{shot, t, dur, co, kieu, nv, dong, thoai, loai, dau_shot, boicanh, gio, ly_do}]
export function kiemNhip(cuts, shots, tong) {
  const L = []; const add = (ma, c, msg) => L.push({ ma, shot: c?.shot, t: c?.t, msg });
  cuts.forEach((c, i) => {
    if (c.loai === 'danh') return; const [, mx] = CONG_THUC[c.loai] || [2.5, 6];
    const vang = !chinh(shots[c.iS]?.S.nv).length; // không người: toàn cảnh/ cẩu máy dẫn truyện được giữ lâu hơn
    if (c.dur > (c.dong ? (vang ? 15 : 12) : (vang ? 10 : 8)) && !c.ly_do) add('tinh-dai', c, `một góc ${c.dur.toFixed(1)} s (${c.co}${c.dong ? ', máy chạy' : ''}${c.thoai ? ', có thoại' : ''}) không lý do — ghi "ly_do" nếu cố ý`);
    else if (!vang && c.dur > mx * (c.dong ? 1.6 : 1.3)) add('vuot-loai', c, `cảnh ${c.loai} cú ${c.dur.toFixed(1)} s (chuẩn ${CONG_THUC[c.loai].join('–')} s)`);
    const p = cuts[i - 1], q = cuts[i - 2];
    if (p && q && p.loai !== 'danh' && q.loai !== 'danh' && Math.max(c.dur, p.dur, q.dur) - Math.min(c.dur, p.dur, q.dur) <= 0.6 && c.dur >= 1.5 && i + 1 < cuts.length) add('deu', c, `3 cú liền cùng độ dài (${q.dur}/${p.dur}/${c.dur} s)`);
    if (p && c.co === p.co && c.nv && c.nv === p.nv && !doiGoc(c.goc, p.goc)) add('lap-co', c, `2 cú liền cùng cỡ + cùng người (${p.kieu}→${c.kieu} ${c.co} ${c.nv}${c.dau_shot ? ', qua biên shot' : ''}) = cắt nhảy`);
  });
  // cảnh: thiết lập + chuyển cảnh
  const dauCanh = shots.map((s, i) => i === 0 || s.S.boicanh !== shots[i - 1].S.boicanh || s.S.gio !== shots[i - 1].S.gio);
  shots.forEach((s, i) => { if (!dauCanh[i]) return; let j = i + 1, dai = s.DAI; while (j < shots.length && !dauCanh[j]) dai += shots[j++].DAI; if (dai < 10) return;
    const cc = cuts.filter(c => c.iS >= i && c.iS < j).slice(0, 3); if (!cc.some(c => c.co === 'rong' || c.co === 'toan') && chinh(s.S.nv).length) add('thiet-lap', cc[0], `cảnh mới (${s.S.boicanh}/${s.S.gio}, ${Math.round(dai)} s) không có cú toàn thiết lập trong 3 cú đầu`);
    if (i > 0 && s.S.gio !== shots[i - 1].S.gio && !(s.S.hk?.fade_vao || shots[i - 1].S.hk?.fade_ra || s.chuyen || (shots[i - 1].S.chu || []).some(c => c.kieu === 'tieu-de'))) add('chuyen', cuts.find(c => c.iS === i), `đổi giờ ${shots[i - 1].S.gio}→${s.S.gio} mà cắt thẳng (nên mờ chéo/ cắt đen)`); });
  // hội thoại dài toàn cận
  let run = []; const xet = () => { const d = run.reduce((a, c) => a + c.dur, 0); if (d > 30 && run.every(c => c.co === 'can' || c.co === 'dac-ta')) add('toan-can', run[0], `${Math.round(d)} s hội thoại chỉ có cận`); run = []; };
  for (const c of cuts) { if (c.thoai) run.push(c); else xet(); } xet();
  // K14 — chuỗi cận/ đặc tả liền nhau > 20 s (toàn mặt cùng cỡ, không thấy không gian)
  { let run = []; const xetCan = () => { const d = run.reduce((x, c) => x + c.dur, 0); if (d > 20) add('can-lien', run[0], ` s liền toàn cận/ đặc tả (${run.length} cú, ${run[0].shot}–${run[run.length - 1].shot}) → K14: xen toàn thân/ góc cao/ chi tiết tay`); run = []; };
    for (const c of cuts) { if (/^(can|dac-ta)$/.test(c.co) && c.tu !== 'gian' && c.loai !== 'danh') run.push(c); else xetCan(); } xetCan(); }
  // K13 — đoạn DẪN TRUYỆN dài (lời dẫn "dan" suốt > 60 s): người mới dễ lạc nếu hình cùng một kiểu/ tối (review T53: khoảng không đen 0:20–2:10, 7:30–10:30)
  { let a = -1; const xetDan = (i0, i1) => { const ss = shots.slice(i0, i1); const d = ss.reduce((x, s) => x + s.DAI, 0); if (d <= 60) return;
      const kieu = {}; for (const s of ss) { const k = s.S.boicanh + '/' + s.S.gio; kieu[k] = (kieu[k] || 0) + s.DAI; } const [kMax, dMax] = Object.entries(kieu).sort((x, y) => y[1] - x[1])[0];
      const toi = ss.filter(laToi).reduce((x, s) => x + s.DAI, 0), soKieu = Object.keys(kieu).length; const nghe = ss.filter(s => /vuong-lam|^vl$/.test(Object.keys(s.S.nv || {}).join(' ') + ' ' + Object.values(s.S.nv || {}).map(x => x.ma).join(' '))).length;
      if (dMax / d > 0.6 || toi / d > 0.3 || soKieu < 3) add('dan-dai', cuts.find(c => c.iS === i0), `đoạn dẫn ${Math.round(d)} s (${ss[0].ma}–${ss[ss.length - 1].ma}): ${soKieu} kiểu hình, ${Math.round(100 * dMax / d)}% là ${kMax}, ${Math.round(100 * toi / d)}% tối, ${nghe} shot có VL nghe/ nghĩ → K13: ≤ 20 s cùng kiểu, xen tranh cuộn/ bản đồ/ cảnh sáng/ chữ số liệu + cận VL nghe`); };
    shots.forEach((s, i) => { const dan = laDan(s); if (dan && a < 0) a = i; if (!dan && a >= 0) { xetDan(a, i); a = -1; } }); if (a >= 0) xetDan(a, shots.length); }
  // mở đầu + kết
  const dau = cuts.filter(c => c.t < 15); const moc = dau.some(c => c.dur < 2.2 || /cang|danh/.test(c.loai)) || shots.slice(0, 3).some(s => s.LINES.some(l => /\?/.test(l.text || '')));
  if (!moc) add('moc', dau[0], '15 s đầu không có móc câu (cú nhanh/ căng/ câu hỏi)');
  const cuoi = shots[shots.length - 1]; const ts = (cuoi?.S.chu || []).find(c => /Tập sau/i.test(c.text || ''));
  if (shots.the_tap_sau) { } // dung_v2: thẻ "Tập sau" riêng do ghep_dung.mjs dựng
  else if (!ts) add('ket', cuts[cuts.length - 1], 'không có "Tập sau"'); else if (ts.kieu === 'giua') add('ket', cuts[cuts.length - 1], '"Tập sau" giữa khung, đè mặt/ phụ đề (B13) → thẻ riêng cuối tập');
  // đường cong nhịp cả tập: TB s/cú theo phút phải dao động (mở nhanh → dồn → lắng → cao trào), không phẳng
  const ph = []; for (let a = 0; a + 30 < tong; a += 60) { const c = cuts.filter(x => x.t >= a && x.t < a + 60); if (c.length) ph.push(60 / c.length); }
  if (ph.length >= 3) { const lo = Math.min(...ph), hi = Math.max(...ph); if (hi / lo < 1.5) add('cong', null, `nhịp cả tập phẳng: s/cú theo phút ${ph.map(x => x.toFixed(1)).join(' ')} (cao/thấp ${(hi / lo).toFixed(2)} < 1,5)`); }
  return L;
}

// ---------- kế hoạch tập: chuyển cảnh + móc câu + thẻ tiêu đề/ tập sau (dung_tap.mjs dùng khi ghép) ----------
// chuyen[ma] = {kieu: 'mo-cheo' | 'den' | 'trang' | 'lia', dai} — chuyển VÀO shot ma (đè lên biên shot trước → ma, không đổi tổng thời lượng)
export function keHoachTap(shots, cuts, tong) {
  const chuyen = {}; const loc = s => /sepia|grayscale/.test(s.S.hk?.loc || '');
  // shot tiêu đề cũ của tập (phim-3d: s02 đen 2,6 s chữ "TIÊN NGHỊCH") → thẻ tiêu đề v2 thay vào đúng chỗ đó; không đặt chuyển cảnh kề nó (Mac soát T52: hai thẻ + chớp trắng thừa)
  const td = shots.find(s => s.t0 < 90 && s.DAI <= 5 && (s.S.chu || []).some(c => c.kieu === 'tieu-de'))?.ma || null;
  const sang = s => !/sepia|grayscale|brightness\(0(\.[0-3])?\)/.test(s.S.hk?.loc || '') && Object.values(s.S.nv || {}).some(d => !d.nen) && s.DAI >= 2;
  const iTD = td ? shots.findIndex(s => s.ma === td) : 0; const nTD = shots.slice(iTD + 1).find(sang) || shots.find(sang);
  const nTS = [...shots].reverse().find(sang);
  shots.forEach((s, i) => { if (!i) return; const p = shots[i - 1]; if (s.ma === td || p.ma === td) return; if (s.S.chuyen) { chuyen[s.ma] = typeof s.S.chuyen === 'string' ? { kieu: s.S.chuyen, dai: 0.5 } : s.S.chuyen; return; }
    if (p.S.hk?.fade_ra || s.S.hk?.fade_vao) return; // shot đã tự mờ
    const doiNoi = s.S.boicanh !== p.S.boicanh, doiGio = s.S.gio !== p.S.gio;
    if (loc(s) !== loc(p)) { chuyen[s.ma] = { kieu: 'trang', dai: 0.5, ly_do: 'hồi tưởng' }; return; }
    const pL = (p.LINES || []).filter(l => l.text).slice(-1)[0]; const soc = (p.S.hk?.va || []).some(v => v[0] > p.DAI - 1.2) || (p.S.hk?.loe || []).some(v => v[0] > p.DAI - 1.2) || (pL && /!$/.test(pL.text.trim()) && pL.at + (pL.dur || 2) > p.DAI - 1.2 && doiNoi);
    if (soc && doiNoi) { chuyen[s.ma] = { kieu: 'den', dai: 0.6, ly_do: 'cú sốc → cắt đen' }; return; }
    if (doiGio) { chuyen[s.ma] = { kieu: 'mo-cheo', dai: 0.8, ly_do: 'thời gian trôi' }; return; }
    const bay = x => Object.values(x.S.nv || {}).some(d => (d.hd || []).some(a => /dung-kiem|bay|ngu-kiem/.test(a.hd || '')));
    if (doiNoi && (bay(p) || bay(s))) { chuyen[s.ma] = { kieu: 'lia', dai: 0.35, ly_do: 'di chuyển nhanh → lia' }; return; }
    if (doiNoi) { chuyen[s.ma] = { kieu: 'mo-cheo', dai: 0.5, ly_do: 'đổi nơi' }; return; }
    if (laDan(p) && laDan(s) && s.DAI >= 3 && p.DAI >= 3) chuyen[s.ma] = { kieu: 'mo-cheo', dai: 0.7, ly_do: 'minh hoạ lời dẫn (K13)' }; // đoạn dẫn truyện: hoà hình như tranh kể chuyện, không cắt cứng
  });
  // J/L-CUT QUA BIÊN SHOT (lượt 14): âm trộn cố định theo shot nên không dời tiếng; dời HÌNH bằng cách mượn khung đứng yên — tổng khung giữ nguyên, tiếng vẫn khớp.
  //   J: câu đầu shot sau (người khác nói, at ≤ 0,8 s) → k khung đầu shot sau = khung cuối shot trước đứng yên: nghe người mới trước khi thấy mặt.
  //   L: câu cuối shot trước kéo tới sát biên, shot sau im ≥ 1,2 s → k khung cuối shot trước = khung đầu shot sau: tiếng người trước phủ lên hình người nghe.
  //   Bỏ qua: biên đã có chuyển cảnh, kề shot tiêu đề, máy đang chạy ở biên, va chạm/ loé sát biên, trận đấu. Xen kẽ (không phải biên nào cũng J/L) để không thành máy.
  const jl = {}; let demJL = 0;
  const mocCuoi = s => { const M = Array.isArray(s.S.may) ? s.S.may : []; return M.reduce((a, m) => ((m.t ?? 0) >= (a?.t ?? -1) ? m : a), null); };
  const dong = m => !!(m && (m.den || m.duong || m.kieu === 'quay-vong'));
  shots.forEach((s, i) => { if (!i) return; const p = shots[i - 1]; if (chuyen[s.ma] || s.ma === td || p.ma === td || p.loai === 'danh' || s.loai === 'danh') return;
    if (p.S.hk?.fade_ra || s.S.hk?.fade_vao || dong(mocCuoi(p)) || dong((s.S.may || [])[0])) return;
    if ((p.S.hk?.va || []).some(v => v[0] > p.DAI - 1) || (s.S.hk?.va || []).some(v => v[0] < 1)) return;
    const Ls = (s.LINES || []).filter(l => l.text), Lp = (p.LINES || []).filter(l => l.text); const dau = Ls[0], cuoi = Lp[Lp.length - 1];
    if (dau && dau.at <= 0.8 && dau.nv && (!cuoi || cuoi.nv !== dau.nv) && demJL++ % 2 === 0) { const k = Math.round(Math.min(0.75, dau.at + 0.35) * 24); if (k >= 6 && s.DAI * 24 > k + 24) jl[s.ma] = { kieu: 'J', k }; return; }
    if (cuoi && cuoi.at + (cuoi.dur || 2) > p.DAI - 0.4 && (!dau || dau.at > 1.2) && demJL++ % 2 === 0) { const k = 8; if (p.DAI * 24 > k + 24) jl[s.ma] = { kieu: 'L', k }; } });
  // móc câu: đoạn 4–6 s căng nhất ở 25–85% tập (đòn đánh/ câu hỏi/ câu thét), chiếu trước tiêu đề
  const ds = []; let toiNhat = null; for (const s of shots) { if (s.t0 < tong * 0.25 || s.t0 > tong * 0.85) continue;
    const L = (s.LINES || []).filter(l => l.text); let d = (s.loai === 'danh' ? 3 : /cang/.test(s.loai) ? 2 : 0) + L.filter(l => /[!?]/.test(l.text)).length + ((s.S.hk?.va || []).length ? 1 : 0) + (s.S.hk?.loe ? 0.5 : 0);
    // móc câu là 5 s đầu tiên khán giả thấy: phải SÁNG và có người (review T52 v2: mở tập khung gần đen, K6) — cảnh đêm/ hang/ lọc tối bị trừ, không người thì bỏ
    const toi = /dem|toi|chang-vang/.test(s.S.gio || '') || /^hang|hang-/.test(s.S.boicanh || '') || /brightness\(0(\.[0-7]\d*)?\)/.test(s.S.hk?.loc || '') || /may-xam|hang|dem/.test(JSON.stringify(s.S.dienanh || '')) || (s.S.hu || []).filter(h => /khoi|bui-no|suong/.test(h.loai)).length >= 4; // khói/ bụi dày cũng làm khung đục tối (T52 s62)
    if (s.S.khong_moc) continue; /* shot tự xin không làm móc câu */ if (!Object.values(s.S.nv || {}).some(x => !x.nen) || s.S.hk?.fade_vao || s.S.hk?.fade_ra) continue; if (/sepia|grayscale/.test(s.S.hk?.loc || '')) d -= 1.5; // hồi tưởng không làm móc câu nếu có cảnh hiện tại
    if (toi) d -= 5; else if (/sang|trua|chieu/.test(s.S.gio || '')) d += 0.5;
    if (d > 0) ds.push({ d, s }); if (toi && d + 5 > 1 && (!toiNhat || d > toiNhat.d)) toiNhat = { d, s }; }
  ds.sort((x, y) => y.d - x.d); if (!ds.length && toiNhat) ds.push(toiNhat); // cả tập toàn cảnh tối (hang): vẫn có móc câu, lấy cảnh căng nhất
  const mocCua = x => ({ shot: x.s.ma, tu: +(x.s.t0 + Math.max(0, Math.min(x.s.DAI - 5, 0.2))).toFixed(2), dai: +Math.min(5, Math.max(3, x.s.DAI)).toFixed(2) });
  const moc = ds[0] ? mocCua(ds[0]) : null, moc_ung = ds.slice(1, 4).map(mocCua); // ghep_dung đo độ sáng thật của móc câu; tối (K6 tái phát ở T54) thì thử ứng viên kế
  return { chuyen, jl, moc, moc_ung, the_td: td, nen_td: nTD ? { shot: nTD.ma, t: +(nTD.DAI * 0.5).toFixed(2) } : null, nen_ts: nTS ? { shot: nTS.ma, t: +(nTS.DAI * 0.5).toFixed(2) } : null };
}

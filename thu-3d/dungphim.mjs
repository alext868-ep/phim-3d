// ĐẠO DIỄN DỰNG (phim-dung-phim): đo nhịp dựng cả tập từ shot + giong.json, KHÔNG render.
//   node dungphim.mjs tap-50 [tap-48 …]      → bảng nhịp + lỗi nhịp (in ra + kiem/dung-tap-NN.txt)
//   node dungphim.mjs tap-50 --json          → in JSON chi tiết từng cú (để phân tích)
//   node dungphim.mjs tap-50 --truoc         → đo như engine CŨ (không có lượt dựng engine/dungphim.js) để so trước/ sau
// Mô phỏng đúng đường ống máy quay của shot.html: công thức đấu → phuMay/ chenMayDanh → phuThoai → dungPhim (engine/dungphim.js).
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { phuMay, phuMayDanh, phuThoai } from './engine/mayquay.js';
import { bangThoiGian, nangTran, chenMayDanh } from './engine/trandau.js';
import { moRongDau, danDoanBay, tachNga } from './engine/congthuc.js';
import { dungPhim, coCat, loaiCanh, nhipCanh, loaiTheoNhip, gocMay, CONG_THUC, kiemNhip, keHoachTap } from './engine/dungphim.js';
const ROOT = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2); const taps = args.filter(a => !a.startsWith('--')); const JS = args.includes('--json'), TRUOC = args.includes('--truoc');

export function catTap(tap, o = {}) {
  const SD = path.join(ROOT, 'shot', tap); const T = JSON.parse(fs.readFileSync(path.join(SD, 'tap.json'), 'utf8'));
  const GG = fs.existsSync(path.join(SD, 'giong.json')) ? JSON.parse(fs.readFileSync(path.join(SD, 'giong.json'), 'utf8')) : {};
  // lượt 1: đưa từng shot qua đúng đường ống máy của shot.html (tới phuThoai), xếp loại cảnh
  let t0 = 0; const shots = T.shots.map(ma => {
    const S = JSON.parse(fs.readFileSync(path.join(SD, ma + '.json'), 'utf8')); S.ma = S.ma || ma; const G = GG[ma] || {};
    const DAI = G.dai || S.dai || 4, LINES = G.thoai || S.thoai || [];
    try { danDoanBay(S); tachNga(S); moRongDau(S); } catch { }
    let VA = 0, TG = null; try { VA = nangTran(S, DAI, 24); TG = bangThoiGian(S, DAI, 24); } catch { }
    if (S.may && !Array.isArray(S.may) && S.may.tu_dong) { S.may = S.may.tu_dong === 'giao-dau' ? phuMayDanh(S.may, S, DAI) : phuMay(S.may, LINES, DAI); S.may.forEach(m => m._tu = 1); }
    try { chenMayDanh(S, TG, DAI, VA); } catch { }
    if (S.phu_thoai !== false && Array.isArray(S.may)) S.may = phuThoai(S, LINES, DAI, S.nv || {});
    const s = { ma, S, DAI, LINES, loai: loaiCanh(S, LINES), t0 }; t0 += DAI; return s;
  });
  const NC = nhipCanh(shots);
  // lượt 2: dựng từng shot theo thứ tự (ngữ cảnh shot trước) → danh sách cú cắt
  const cuts = [];
  shots.forEach((s, iS) => {
    const { ma, S, DAI, LINES, loai } = s; const lc = cuts[cuts.length - 1];
    const ctx = { loai, ...NC[iS], truoc: lc && !NC[iS].dau_canh ? { _co: lc.co, kieu: lc.kieu, nv: lc.nv } : null, sua_dau: true, d_truoc: cuts.slice(-2).map(c => c.dur), can_lien: (() => { let r = 0; for (let j = cuts.length - 1; j >= 0 && /^(can|dac-ta)$/.test(cuts[j].co) && cuts[j].tu !== 'gian'; j--) r += cuts[j].dur; return +r.toFixed(2); })() };
    s.ctx = ctx; if (!o.truoc && Array.isArray(S.may)) S.may = dungPhim(S, LINES, DAI, S.nv || {}, ctx);
    const M = (Array.isArray(S.may) ? S.may : [{ t: 0 }]).slice().sort((a, b) => (a.t ?? 0) - (b.t ?? 0));
    // gộp mốc "liền" (máy lướt nối tiếp, không phải cú cắt thấy được) và mốc trùng giờ
    const cat = []; M.forEach((m, i) => { const tm = Math.max(0, m.t ?? 0); if (tm >= DAI - 0.05) return; const p = M[i - 1];
      if (cat.length && tm - cat[cat.length - 1].t < 0.01) { cat[cat.length - 1] = { t: cat[cat.length - 1].t, m }; return; }
      if (p && p.den && p.den.vi && m.vi && JSON.stringify(p.den.vi) === JSON.stringify(m.vi) && !m.kieu) return; // lướt tiếp
      cat.push({ t: tm, m }); });
    if (!cat.length || cat[0].t > 0.01) cat.unshift({ t: 0, m: M[0] || {} });
    cat.forEach((c, i) => { const b = cat[i + 1]?.t ?? DAI; const dur = b - c.t;
      const thoai = LINES.some(l => l.text && l.at < b && l.at + (l.dur || 2) > c.t);
      cuts.push({ shot: ma, iS, t: +(s.t0 + c.t).toFixed(2), tl: +c.t.toFixed(2), dur: +dur.toFixed(2), co: coCat(c.m, S), kieu: c.m.kieu || (c.m.vi ? 'tay' : '?'), nv: c.m.nv || (c.m.vi && c.m.vi.nv) || null,
        dong: !!(c.m.den || c.m.duong || c.m.kieu === 'quay-vong'), thoai, loai: loaiTheoNhip(loai, o.truoc ? null : NC[iS].nhip), goc: gocMay(c.m, S), nhip: NC[iS].nhip, dau_shot: i === 0, boicanh: S.boicanh, gio: S.gio, tu: c.m._dung || (c.m._tu ? 'tu' : null), ly_do: c.m.ly_do || S.giu_lau || null }); });
  });
  if (!o.truoc) { const K = keHoachTap(shots, cuts, t0); shots.ke = K; for (const s of shots) if (K.chuyen[s.ma]) s.chuyen = K.chuyen[s.ma]; // bảng kiểm tính cả chuyển cảnh/ thẻ do kế hoạch dựng tạo
    const n = +(tap.match(/\d+$/) || [0])[0]; if (T.tap_sau || (n && fs.existsSync(path.join(ROOT, 'shot', 'tap-' + String(n + 1).padStart(2, '0'), 'tap.json'))) || (shots[shots.length - 1]?.S.chu || []).some(c => /Tập sau/i.test(c.text || ''))) shots.the_tap_sau = true; }
  return { T, cuts, shots, tong: t0 };
}
const f1 = x => (Math.round(x * 10) / 10).toFixed(1);
function bao(tap, R) {
  const { cuts, shots, tong } = R; const d = cuts.map(c => c.dur).sort((a, b) => a - b); const q = p => d[Math.min(d.length - 1, Math.floor(p * d.length))];
  const tb = tong / cuts.length; const bins = [[0, 1], [1, 2], [2, 3], [3, 5], [5, 8], [8, 1e9]].map(([a, b]) => cuts.filter(c => c.dur >= a && c.dur < b).length);
  let doiCo = 0; for (let i = 1; i < cuts.length; i++) if (cuts[i].co !== cuts[i - 1].co) doiCo++;
  const L = kiemNhip(cuts, shots, tong);
  const theoLoai = {}; for (const c of cuts) { const x = theoLoai[c.loai] ||= { n: 0, s: 0 }; x.n++; x.s += c.dur; }
  const canh = shots.filter((s, i) => i === 0 || s.S.boicanh !== shots[i - 1].S.boicanh || s.S.gio !== shots[i - 1].S.gio).length;
  const chuyen = shots.filter(s => s.S.hk?.fade_vao || s.S.hk?.fade_ra || s.S.chuyen || s.chuyen).length;
  // đường cong: TB độ dài cú theo từng phút
  const cong = []; for (let a = 0; a < tong; a += 60) { const c = cuts.filter(x => x.t >= a && x.t < a + 60); cong.push(c.length ? f1(60 / c.length) : '-'); }
  const out = [];
  out.push(`## ${tap} — ${R.T.tieu_de || ''}`);
  out.push(`Dài ${Math.floor(tong / 60)}'${String(Math.round(tong % 60)).padStart(2, '0')}" · ${shots.length} shot · **${cuts.length} cú cắt** · TB **${f1(tb)} s**/cú · trung vị ${f1(q(0.5))} · p10 ${f1(q(0.1))} · p90 ${f1(q(0.9))} · dài nhất ${f1(d[d.length - 1])} s`);
  out.push(`Phân bố: <1 s ${bins[0]} · 1–2 ${bins[1]} · 2–3 ${bins[2]} · 3–5 ${bins[3]} · 5–8 ${bins[4]} · **>8 s ${bins[5]}** · đổi cỡ cảnh ${Math.round(100 * doiCo / Math.max(1, cuts.length - 1))}% số cắt · ${canh} cảnh (đổi bối cảnh/ giờ) · ${chuyen} shot có chuyển cảnh (mờ/ đen)`);
  out.push(`Theo loại: ` + Object.entries(theoLoai).map(([k, v]) => `${k} ${v.n} cú TB ${f1(v.s / v.n)} s (chuẩn ${CONG_THUC[k] ? CONG_THUC[k].join('–') : '?'})`).join(' · '));
  out.push(`Đường cong (s/cú theo phút): ${cong.join(' → ')}`);
  const nhom = {}; for (const l of L) (nhom[l.ma] ||= []).push(l);
  // đối chiếu mốc chấm mặt 10 (dung-phim.md §6) — phim-review chấm nhanh; phần "xem video" (J/L-cut, móc câu, thẻ) vẫn phải nhìn tận mắt
  { const n = k => (nhom[k] || []).length; const m = cuts.map(c => c.dur), tbm = m.reduce((a, x) => a + x, 0) / m.length, cv = Math.sqrt(m.reduce((a, x) => a + (x - tbm) ** 2, 0) / m.length) / tbm;
    const ph = []; for (let a = 0; a + 30 < tong; a += 60) { const c = cuts.filter(x => x.t >= a && x.t < a + 60); if (c.length) ph.push(60 / c.length); } const cao = ph.length ? Math.max(...ph) / Math.min(...ph) : 1;
    const K = R.shots.ke || null; const jl = K ? Object.keys(K.jl || {}).length : null;
    const muc4 = [[n('deu') <= 8, `đều ${n('deu')} ≤ 8`], [n('lap-co') <= 1, `cắt nhảy ${n('lap-co')} ≤ 1`], [cv >= 0.4, `CV ${cv.toFixed(2)} ≥ 0,4`], [cao >= 1.5, `đường cong cao/thấp ${cao.toFixed(2)} ≥ 1,5`],
      [!n('thiet-lap') && !n('chuyen') && !n('ket') && !n('moc'), `thiết lập/ chuyển/ kết/ móc: ${n('thiet-lap') + n('chuyen') + n('ket') + n('moc')} lỗi`], [!n('tinh-dai'), `cú > 8 s không lý do: ${n('tinh-dai')}`]];
    const muc3 = !n('tinh-dai') && n('deu') <= 20 && n('lap-co') <= 5 && tbm >= 2.5 && tbm <= 4;
    const dat4 = muc4.every(x => x[0]); out.push(`Mốc mặt 10 (theo số đo tệp shot): **${dat4 ? (cv >= 0.5 ? '5' : '4') : muc3 ? '3' : '2'}** — ` + muc4.map(([ok, s]) => (ok ? '✓ ' : '✗ ') + s).join(' · ') + (jl != null ? ` · J/L-cut qua biên: ${jl}` : '') + ' (cần xem video: phản ứng, J/L, chuyển cảnh, móc câu, thẻ)'); }
  out.push(`Lỗi nhịp: ${L.length} — ` + Object.entries(nhom).map(([k, v]) => `${k} ×${v.length}`).join(' · '));
  for (const l of L.slice(0, 60)) out.push(`- [${l.ma}] ${l.shot || ''} ${l.t != null ? f1(l.t) + ' s' : ''}: ${l.msg}`);
  if (L.length > 60) out.push(`- … còn ${L.length - 60}`);
  return { text: out.join('\n'), so: { cuts: cuts.length, tb, p90: q(0.9), dai8: bins[5], doiCo: doiCo / Math.max(1, cuts.length - 1), loi: L.length, tong } };
}

if (taps.length && import.meta.url === 'file:///' + process.argv[1].replace(/\\/g, '/').replace(/^\//, '')) {
  for (const tap of taps) {
    const R = catTap(tap, { truoc: TRUOC });
    if (JS) { console.log(JSON.stringify(R.cuts)); continue; }
    const b = bao(tap, R); console.log(b.text + '\n');
    if (!TRUOC) { fs.mkdirSync(path.join(ROOT, 'kiem'), { recursive: true }); fs.writeFileSync(path.join(ROOT, 'kiem', 'dung-' + tap + '.txt'), b.text + '\n'); }
    if (args.includes('--ke-hoach')) console.log(JSON.stringify(keHoachTap(R.shots, R.cuts, R.tong), null, 1));
    if (args.includes('--ghi')) console.log('ghi', ghiKeHoach(tap, R));
  }
}
// dung.json: ngữ cảnh liên shot cho engine (shot.html đọc như giong.json) + kế hoạch ghép cho dung_tap.mjs
export function ghiKeHoach(tap, R = catTap(tap)) {
  const SD = path.join(ROOT, 'shot', tap); const K = keHoachTap(R.shots, R.cuts, R.tong);
  const n = +(tap.match(/\d+$/) || [0])[0]; let tapSau = R.T.tap_sau || null;
  const sau = path.join(ROOT, 'shot', 'tap-' + String(n + 1).padStart(2, '0'), 'tap.json'); if (!tapSau && n && fs.existsSync(sau)) tapSau = (JSON.parse(fs.readFileSync(sau, 'utf8')).tieu_de || '').replace(/^.*?Tập \d+:\s*/, '');
  const cuoi = R.shots[R.shots.length - 1]; const chuTS = (cuoi?.S.chu || []).find(c => /Tập sau/i.test(c.text || ''));
  if (!tapSau && chuTS) tapSau = chuTS.text.replace(/^Tập sau:\s*/i, '');
  const D = { ban: 1, tao: 'dungphim.mjs', shots: Object.fromEntries(R.shots.map(s => [s.ma, s.ctx])), chuyen: K.chuyen, jl: K.jl, moc: K.moc, moc_ung: K.moc_ung, the_td: K.the_td, nen_td: K.nen_td, nen_ts: K.nen_ts,
    tieu_de: R.T.tieu_de || tap, tap_sau: tapSau, bo_chu_tap_sau: !!chuTS };
  fs.writeFileSync(path.join(SD, 'dung.json'), JSON.stringify(D, null, 1) + '\n'); return path.join(SD, 'dung.json');
}
export { bao };

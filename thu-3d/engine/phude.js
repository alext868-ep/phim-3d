// Chia phụ đề cho dễ đọc: mỗi lần hiện ≤ ~12 từ (≤ 2 dòng ngắn), ưu tiên cắt ở dấu câu; thời gian mỗi đoạn chia theo độ dài chữ.
const soTu = x => x.trim().split(/\s+/).filter(Boolean).length;
export function chiaPhuDe(text, MAXW = 12) {
  let ps = text.split(/(?<=[.!?…;:])\s+|\s+(?=—)/).map(x => x.trim()).filter(Boolean);
  ps = ps.flatMap(p => (soTu(p) <= MAXW ? [p] : p.split(/(?<=,)\s+/)));
  ps = ps.flatMap(p => { const w = p.split(/\s+/); if (w.length <= MAXW) return [p]; const n = Math.ceil(w.length / MAXW), k = Math.ceil(w.length / n), out = []; for (let i = 0; i < w.length; i += k) out.push(w.slice(i, i + k).join(' ')); return out; });
  const out = [];
  for (const p of ps) {
    const last = out[out.length - 1];
    if (last && ((soTu(last) + soTu(p) <= MAXW && (!/[.!?…]$/.test(last) || soTu(last) <= 4 || soTu(p) <= 4)) || (soTu(p) <= 2 && soTu(last) + soTu(p) <= MAXW + 2))) out[out.length - 1] = last + ' ' + p;
    else out.push(p);
  }
  return out.map(x => x.replace(/^[—–-]+\s*/, '').replace(/\s*—$/, '')).filter(Boolean);
}

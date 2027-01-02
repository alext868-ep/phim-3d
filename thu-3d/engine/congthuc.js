// CongThuc (phim-my-thuat, backlog B5): công thức cảnh ĐẤU PHÁP THUẬT 4 nhịp — viết một dòng, engine tự dựng đủ tư thế + hiệu ứng + khung va chạm.
//   "dau": [{"a": "tsh", "b": "dt", "tu": 0.6, "mau": "lam", "co": 1, "chieu": "kiem-khi" | "chuong", "lui": 1.4}]
//   1 chuẩn bị (tu):       a kết ấn + pháp trận dưới chân + hào quang linh lực màu `mau`
//   2 ra chiêu (tu+0.9):   a phất tay (kiếm chỉ) + vệt tay + kiếm khí lõi trắng viền màu lao tới b (chieu 'chuong': chưởng khí ngắn, to)
//   3 va chạm (+0.55):     loé + vòng sóng + tia lửa + đá vụn + méo hình tại ngực b; khung va chạm (hk.va) → rung/ chớp/ tiếng nổ; tóc áo b bay ngược
//   4 dư âm:               b bị hất lùi `lui` m (bi-day) + bụi mặt đất; a thu thế (một tay sau lưng)
// Máy: dùng "may": {"tu_dong": "giao-dau", "nv": [a, b]} → tự cắt cận trước đòn/ toàn thân lúc va chạm theo hk.va.
const vi0 = d => { const h = (d?.hd || [])[0] || {}; const v = h.vi || h.tu || [0, 0]; return [v[0], v.length > 2 ? v[2] : v[1]]; };
export function moRongDau(S) {
  if (!Array.isArray(S.dau) || !S.nv) return;
  S.hu = S.hu || []; S.hk = S.hk || {}; S.hk.va = S.hk.va || []; S.hk.rung = S.hk.rung || [];
  for (const q of S.dau) {
    const A = S.nv[q.a], B = S.nv[q.b]; if (!A || !B) continue; const mau = q.mau || 'lam', co = q.co ?? 1;
    const [ax, az] = vi0(A), [bx, bz] = vi0(B); const dx = bx - ax, dz = bz - az, L = Math.hypot(dx, dz) || 1, ux = dx / L, uz = dz / L;
    const t1 = q.tu ?? 0.5, t2 = t1 + (q.chuan_bi ?? 0.9), t3 = t2 + (q.bay ?? (q.chieu === 'chuong' ? 0.35 : 0.55)), t4 = t3 + 0.9;
    const huongA = Math.atan2(dx, dz) * 180 / Math.PI, huongB = Math.atan2(-dx, -dz) * 180 / Math.PI;
    const base = { hd: 'dung', vi: [ax, az], huong: huongA, trong_tam: 0 };
    A.hd = (A.hd || []).filter(h => (h.t0 ?? 0) < t1 - 0.05);
    A.hd.push({ ...base, t0: t1, tay: 'ket-an' }, { ...base, t0: t2 - 0.05, tay: 'ket-an-1', tron: 0.15 }, { ...base, t0: t2 + 0.1, tay: 'vung-tay', tron: 0.1 }, { ...base, t0: t4, tay: 'mot-tay-sau', tron: 0.5 });
    A.nhin = [[0, 'nv:' + q.b]];
    S.hu.push({ loai: 'phap-tran', nv: q.a, co: 1.3 * co, mau, tu: t1 + 0.1, den: t4 + 0.6, xoay: 0.9 });
    S.hu.push({ loai: 'hao-quang', nv: q.a, mau, tu: t1 + 0.2, den: t3 });
    S.hu.push({ loai: 'vet-tay', nv: q.a, bo: 'tayP', tu: t2 - 0.05, den: t2 + 0.45, mau, rong: 0.13 * co });
    const Ay = 1.3, By = 1.15, Pa = [ax + ux * 0.45, Ay, az + uz * 0.45], Pb = [bx - ux * 0.15, By, bz - uz * 0.15];
    if (q.chieu === 'chuong') S.hu.push({ loai: 'song-khi', vi: [ax + ux * 0.6, Ay, az + uz * 0.6], huong: [ux, 0, uz], tu: t2 + 0.05, mau, co: 1.2 * co });
    else S.hu.push({ loai: 'kiem-khi', a: Pa, b: Pb, tu: t2 + 0.05, den: t3, mau, rong: 0.36 * co, cong: [0, 0.3, 0] });
    S.hu.push({ loai: 'va-cham', vi: Pb, tu: t3, mau, co: 0.9 * co, dat: 0, n_da: 14 });
    S.hu.push({ loai: 'bui-no', vi: [bx, 0.05, bz], tu: t3 + 0.05, co: 0.9 * co });
    S.hk.va.push([t3, 0.8 * co]); S.hk.rung.push([t3, 0.3 * co]);
    const lui = q.lui ?? 1.3; B.hd = (B.hd || []).filter(h => (h.t0 ?? 0) < t3 - 0.05);
    B.hd.push({ hd: 'bi-day', t0: t3, vi: [bx, bz], den: [bx + ux * lui, bz + uz * lui], huong: huongB, bay: 0.55, cao: 0.25, cat: true });
    B.gio_toc = [[t3, [ux * 2.2, 0.6, uz * 2.2]], [t4 + 0.8, [0, 0.2, 0]]];
    B.bieucam = (B.bieucam || []).concat([[t3, { angry: 0.2, surprised: 0.7 }]]);
  }
}

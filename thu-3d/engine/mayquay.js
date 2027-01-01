// MayQuay: danh sách mốc máy trong shot. Mỗi mốc là một cú máy (cắt cứng khi sang mốc mới).
// {t, vi:[x,y,z] | {nv, bo, goc, xa, cao}, nhin:[x,y,z] | "nv:ma:bo", fov, den:{vi,nhin,fov} (máy đẩy/lia tới cuối mốc), lac (rung tay máy), nghieng}
import { THREE, V, V3, sm, clamp, lerp, hash, deg } from './core.js';
import { diemNhin } from './hanhdong.js';

function viTri(v, ctx) {
  if (Array.isArray(v)) return V3(v);
  if (v && v.nv) {
    const nv = ctx.nv[v.nv]; if (!nv) return V(0, 1.5, 5);
    const c = nv.diem(v.bo || 'dau'); const h = nv.root.rotation.y + deg(v.goc || 0);
    return c.add(V(Math.sin(h) * (v.xa || 1.2), v.cao || 0, Math.cos(h) * (v.xa || 1.2)));
  }
  return V(0, 1.5, 5);
}
function nhinVao(n, ctx) { if (n && n.nv) { const nv = ctx.nv[n.nv]; const p = nv ? nv.diem(n.bo || 'dau') : V(); if (n.lech) p.add(V3(n.lech)); return p; } return diemNhin(n, ctx) || V(0, 1, 0); }

export function datMay(cam, list, t, ctx, dai) {
  let i = 0; for (let k = 0; k < list.length; k++) if ((list[k].t ?? 0) <= t) i = k;
  const c = list[i]; const t0 = c.t ?? 0, t1 = list[i + 1]?.t ?? dai; const u = c.tuyen ? clamp((t - t0) / (t1 - t0)) : sm((t - t0) / (t1 - t0));
  let p = viTri(c.vi, ctx), n = nhinVao(c.nhin, ctx), f = c.fov || 35;
  if (c.den) { p = p.lerp(viTri(c.den.vi ?? c.vi, ctx), u); n = n.lerp(nhinVao(c.den.nhin ?? c.nhin, ctx), u); f = lerp(f, c.den.fov ?? f, u); }
  if (c.lac) { const a = c.lac * 0.01; p.add(V(Math.sin(t * 1.3) * a, Math.sin(t * 1.7 + 1) * a, Math.sin(t * 1.1 + 2) * a)); }
  cam.fov = f; cam.position.copy(p); cam.up.set(0, 1, 0); cam.lookAt(n); if (c.nghieng) cam.rotateZ(deg(c.nghieng));
  cam.updateProjectionMatrix(); return i;
}

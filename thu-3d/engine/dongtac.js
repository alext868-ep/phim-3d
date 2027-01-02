// DongTac (phim-my-thuat 02/01/2027): động tác clip xương Mixamo (kho OpenGame, tải bằng `node opengame_tai.mjs` vào tai-ve/opengame/anim/ — KHÔNG có trong git)
// → retarget sang xương VRM humanoid chuẩn hoá (cách của three-vrm: q' = quayCha_nghỉ · q · quayXương_nghỉ⁻¹), chồng lên tư thế engine với trọng số + mặt nạ theo vùng.
//  - Không có tệp clip → bỏ qua, engine chạy như cũ (động tác tự viết là dự phòng).
//  - Hông: lấy nhịp lên xuống (tỉ lệ theo chiều cao hông nhân vật); trôi ngang bỏ đi (gốc do engine dẫn đường) trừ khi c.dich (clip một lần: ngã, lùi…).
//  - Đầu/ cổ chỉ lấy 35% để giữ hướng nhìn của engine; tay đang cầm đồ (camnam) hoặc đang với tới vật (tay isWorld) giữ nguyên tay engine.
//  - Trộn clip: tính thẳng từ dòng thời gian hành động (p.clip0 + p.clipK) → không phụ thuộc khung trước, render chia đoạn không giật.
import { THREE } from './core.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const MAP = { Hips: 'hips', Spine: 'spine', Spine1: 'chest', Spine2: 'upperChest', Neck: 'neck', Head: 'head' };
for (const [S, s] of [['Left', 'left'], ['Right', 'right']]) {
  Object.assign(MAP, { [S + 'Shoulder']: s + 'Shoulder', [S + 'Arm']: s + 'UpperArm', [S + 'ForeArm']: s + 'LowerArm', [S + 'Hand']: s + 'Hand', [S + 'UpLeg']: s + 'UpperLeg', [S + 'Leg']: s + 'LowerLeg', [S + 'Foot']: s + 'Foot', [S + 'ToeBase']: s + 'Toes',
    [S + 'HandThumb1']: s + 'ThumbMetacarpal', [S + 'HandThumb2']: s + 'ThumbProximal', [S + 'HandThumb3']: s + 'ThumbDistal' });
  for (const [F, f] of [['Index', 'Index'], ['Middle', 'Middle'], ['Ring', 'Ring'], ['Pinky', 'Little']]) Object.assign(MAP, { [S + 'Hand' + F + '1']: s + f + 'Proximal', [S + 'Hand' + F + '2']: s + f + 'Intermediate', [S + 'Hand' + F + '3']: s + f + 'Distal' });
}
const TAY = /Shoulder|UpperArm|LowerArm|Hand|Thumb|Index|Middle|Ring|Little/, CHAN = /UpperLeg|LowerLeg|Foot|Toes/, DAU = { neck: 0.35, head: 0.35 };
// tên tiếng Việt → clip (shot ghi "clip": "cui-chao" hoặc thẳng id kho). Bảng đầy đủ + hành động engine tương ứng: thu-3d/ENGINE.md mục ĐỘNG TÁC CLIP
export const CLIP_TEN = {
  // đứng/ thế
  'tho': 'breathing_idle', 'dung-yen': 'standing_idle', 'dung-thuong': 'neutral_idle', 'ngo-quanh': 'look_around_idle', 'buon': 'sad_idle', 'chan': 'bored_idle', 'vui': 'happy_idle',
  'cho-chien': 'fight_idle', 'thu-the': 'ninja_idle', 'phap-the': 'magic_idle', 'thang': 'victory_idle', 'thua': 'defeat_idle',
  // đi/ chạy
  'di': 'standard_walk', 'chay': 'standard_run', 'chay-nhanh': 'fast_run', 'chay-cham': 'slow_run', 'chay-bo': 'jogging', 'rinh': 'sneak_walk', 'lui': 'walk_backward', 'chay-lui': 'run_backward', 'di-thuong': 'injured_walk', 'di-buon': 'sad_walk', 'di-hung': 'brutal_walk',
  // cử chỉ
  'cui-chao': 'formal_bow', 'cam-on': 'thankful', 'vay-tay': 'waving', 'chi-tay': 'pointing_forward', 'gian': 'angry_gesture', 'quat': 'yelling', 'gam': 'roar', 'khieu-khich': 'taunt', 'nhun-vai': 'shrugging', 'gat-dau': 'head_nod_yes', 'vang': 'acknowledging', 'xua-tay': 'dismissing_gesture',
  'cuoi-lon': 'laughing', 'khoc': 'crying', 'that-vong': 'defeated', 'vo-tay': 'clapping', 'reo': 'cheering', 'hao-hung': 'excited',
  // kiếm
  'chem-vao': 'sword_inward_slash', 'chem-ra': 'sword_outward_slash', 'kiem-lien-hoan': 'one_hand_sword_combo', 'dam-kiem': 'thrust_slash', 'dai-kiem': 'great_sword_slash', 'bo-kiem': 'great_sword_attack', 'xoay-chem': 'great_sword_spin_attack', 'nhay-chem': 'great_sword_jump_attack', 'van-khi-kiem': 'great_sword_power_up', 'dam-dao-gam': 'double_dagger_stab',
  // quyền cước
  'dam': 'jab_cross', 'dam-thang': 'cross_punch', 'lien-quyen': 'combo_punch', 'cui-cho': 'elbow_punch', 'da': 'thrust_kick', 'da-vong': 'inside_crescent_kick', 'toan-phong-cuoc': 'hurricane_kick', 'phi-cuoc': 'flying_kick', 'lon-da': 'flip_kick', 'do-don': 'blocking', 'lon-dam': 'backflip_to_uppercut',
  // nhảy/ né/ rơi
  'nhay': 'jump', 'nhay-da': 'running_jump', 'nhay-danh': 'jump_attack', 'nhay-lui': 'jump_away', 'lon-nguoc': 'backflip', 'lon-xuoi': 'front_flip', 'ne-tren-khong': 'aerial_evade', 'ne-xoay': 'corkscrew_evade', 'roi-tu-do': 'falling_idle', 'tiep-dat': 'hard_landing', 'roi-lan': 'falling_to_roll', 'lan-tron': 'dive_roll',
  // pháp thuật
  'cau-lua': 'fireball', 'niem-chu': 'magic_spell_casting', 'tri-thuong': 'magic_heal', 'trieu-hoi': 'summon_spell', 'thi-phap': 'casting_spell', 'chieu-len': 'magic_1h_upward', 'chuong': 'magic_1h_forward', 'quet-chieu': 'magic_1h_sweep', 'song-chuong': 'magic_2h_blast', 'dap-dat': 'magic_2h_slam', 'phong-tia': 'magic_2h_beam',
  // trúng đòn/ ngã
  'trung-don': 'hit_reaction', 'trung-bung': 'body_blow_impact', 'quy-nga': 'livershot_knockdown', 'dau-don': 'agony', 'chet-dung': 'standing_death', 'nga-ngua': 'falling_back_death', 'nga-sap': 'falling_forward_death', 'ngat': 'knocked_out', 'bi-danh-nga': 'knocked_down', 'nga-dap': 'falling_flat_impact', 'dung-day': 'getting_up', 'giay-chet': 'mutant_dying',
};
export const tenClip = x => CLIP_TEN[x] || x;
export const DT = {}; // id → { dai, lap, tr: [{bone, ip}], hip: {ip, y0, x0, z0}, toc }
const loader = new GLTFLoader(); const GOC = '/tai-ve/opengame/anim/';

async function napMot(id) {
  let g; try { const r = await fetch(GOC + id + '.glb', { method: 'HEAD' }); if (!r.ok) return null; g = await loader.loadAsync(GOC + id + '.glb'); } catch (e) { return null; }
  const clip = g.animations[0]; if (!clip) return null; g.scene.updateMatrixWorld(true);
  const tr = [], qa = new THREE.Quaternion(), qP = new THREE.Quaternion(), qR = new THREE.Quaternion(), v = new THREE.Vector3(); let hip = null;
  for (const t of clip.tracks) {
    const [ten, thuoc] = [t.name.slice(0, t.name.lastIndexOf('.')), t.name.slice(t.name.lastIndexOf('.') + 1)]; const node = g.scene.getObjectByName(ten); if (!node) continue;
    const key = ten.replace(/^mixamorig\d*:?/, ''), bone = MAP[key]; if (!bone) continue;
    if (thuoc === 'quaternion') { node.getWorldQuaternion(qR).invert(); node.parent.getWorldQuaternion(qP); const val = new Float32Array(t.values.length);
      for (let i = 0; i < t.values.length; i += 4) { qa.fromArray(t.values, i).premultiply(qP).multiply(qR); qa.toArray(val, i); }
      tr.push({ bone, ip: new THREE.QuaternionKeyframeTrack(bone, t.times, val).createInterpolant() }); }
    else if (thuoc === 'position' && bone === 'hips') { const val = new Float32Array(t.values.length); for (let i = 0; i < t.values.length; i += 3) { v.fromArray(t.values, i); node.parent.localToWorld(v); v.toArray(val, i); }
      const y0 = node.getWorldPosition(new THREE.Vector3()).y; hip = { ip: new THREE.VectorKeyframeTrack('h', t.times, val).createInterpolant(), y0, x0: val[0], z0: val[2], dz: (val[val.length - 1] - val[2]), dx: (val[val.length - 3] - val[0]) }; }
  }
  const dai = clip.duration; const toc = hip ? Math.hypot(hip.dx, hip.dz) / Math.max(dai, 1e-3) / Math.max(hip.y0, 0.1) : 0; // tốc độ tự nhiên (chiều cao hông / giây) — clip in-place = 0
  return { dai, tr, hip, toc };
}
export async function napDongTac(ids) { let ds = {}; try { const r = await fetch(GOC + '_ds.json'); if (r.ok) ds = await r.json(); } catch (e) { }
  await Promise.all([...new Set(ids.map(tenClip))].filter(id => id && !DT[id]).map(async id => { const c = await napMot(id); if (c) { c.lap = ds[id]?.lap ?? true; DT[id] = c; } })); return Object.keys(DT).length; }
export const coDongTac = id => !!DT[tenClip(id)];
// tốc độ tự nhiên (m/s) của clip đi/ chạy cho nhân vật có hông cao hH (m); clip in-place → mặc định
export const tocTuNhien = (id, hH) => (DT[id]?.toc || 0) * hH || ({ standard_walk: 1.25, standard_run: 3.4, fast_run: 5, slow_run: 2.6, jogging: 2.2, sneak_walk: 0.7, injured_walk: 0.6, sad_walk: 0.8, walk_backward: 1.0 }[id] ?? 1.2);

function layMau(c) { const C = DT[c.id]; if (!C) return null; let tt = c.t ?? 0; tt = (c.lap ?? C.lap) ? ((tt % C.dai) + C.dai) % C.dai : Math.min(Math.max(tt, 0), C.dai - 1e-3);
  const q = {}; for (const { bone, ip } of C.tr) q[bone] = new THREE.Quaternion().fromArray(ip.evaluate(tt)); let h = null; if (C.hip) { const a = C.hip.ip.evaluate(tt); h = [(a[0] - C.hip.x0) / C.hip.y0, a[1] / C.hip.y0, (a[2] - C.hip.z0) / C.hip.y0]; } return { q, h, C }; }
const trongSo = (bone, c, nv, p) => { if (TAY.test(bone)) { const sd = bone.startsWith('left') ? 'L' : 'R'; if (c.tay === false) return 0; if (c.giu_tay?.includes(sd)) return 0; const hT = p['hand' + sd]; if (hT?.isWorld) return 0; if (nv._camTay?.[sd]) return 0; }
  if (c.bo === 'dau') return /^(neck|head|upperChest)$/.test(bone) ? (c.w ?? 1) : 0; // gật/ nghiêng đầu của người nghe
  if ((CHAN.test(bone) || bone === 'hips') && c.bo === 'tren') return 0; /* nửa trên: không lấy hông (đang ngồi/ đi vẫn giữ) */ if (!CHAN.test(bone) && bone !== 'hips' && c.bo === 'duoi') return 0; return (c.bo === 'toan' ? 1 : (DAU[bone] ?? 1)) * (c.w ?? 1); };
const _q = new THREE.Quaternion();
// gọi cuối datTuThe: p.clip {id, t, w, bo:'toan'|'than'|'tren'|'duoi', tay, dich, lap}, p.clip0 (clip hành động trước) + p.clipK (0→1 trộn sang clip hiện tại)
export function apDongTac(nv, p) {
  const c = p.clip && DT[p.clip.id] ? p.clip : null, c0 = p.clip0 && DT[p.clip0.id] ? p.clip0 : null; if (!c && !c0) return;
  const k = c0 ? (p.clipK ?? 1) : 1; const m = c ? layMau(c) : null, m0 = c0 && k < 1 ? layMau(c0) : null; const B = nv.B;
  const bones = new Set([...(m ? Object.keys(m.q) : []), ...(m0 ? Object.keys(m0.q) : [])]);
  const I = new THREE.Quaternion(), thu = (mm, cc, bone) => { const q = mm?.q[bone]; if (!q || !CHAN.test(bone) || (cc.buoc ?? 1) >= 1) return q; return I.clone().slerp(q, cc.buoc); }; // buoc: thu sải chân (áo dài — sải rộng xé vạt áo)
  if (m) for (const b of Object.keys(m.q)) m.q[b] = thu(m, c, b); if (m0) for (const b of Object.keys(m0.q)) m0.q[b] = thu(m0, c0, b);
  for (const bone of bones) { const b = B(bone); if (!b) continue; const eng = b.quaternion.clone();
    const A = m0?.q[bone] ? eng.clone().slerp(m0.q[bone], trongSo(bone, c0, nv, p)) : eng; const Bq = m?.q[bone] ? eng.clone().slerp(m.q[bone], trongSo(bone, c, nv, p)) : eng;
    b.quaternion.copy(m0 ? A.slerp(Bq, k) : Bq); }
  // hông: nhịp lên xuống (+ trôi ngang nếu dich)
  const hb = B('hips'), R = nv.restHips; const hy = (mm, cc) => mm?.h ? R.y * mm.h[1] : null;
  let y = hy(m, c), y0 = hy(m0, c0); if (y != null && c.buoc < 1) y = R.y + (y - R.y) * c.buoc; if (y0 != null && c0.buoc < 1) y0 = R.y + (y0 - R.y) * c0.buoc; const wy = c ? (c.w ?? 1) : 0, wy0 = c0 ? (c0.w ?? 1) : 0;
  const yE = hb.position.y, dropE = R.y - yE; // engine hạ hông (ngồi/ cúi) giữ nguyên phần hạ thêm
  const Y = (yy, w) => yy == null ? yE : yE + (yy - R.y) * w + (dropE > 0.02 ? 0 : 0);
  hb.position.y = m0 ? Y(y0, wy0) * (1 - k) + Y(y, wy) * k : Y(y, wy);
  if (c?.dich && m?.h) { hb.position.x += R.y * m.h[0] * wy; hb.position.z += R.y * m.h[2] * wy; }
}

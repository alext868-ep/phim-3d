// DienAnh: hậu kỳ + ánh sáng kiểu phim điện ảnh 3D (phiên phim-my-thuat sở hữu).
// Dựng HDR tuyến tính → bloom → tia sáng (god rays) → chấm màu: tone mapping AgX/ACES, sương chiều sâu lạnh, tách nền (nền lạnh/ nhạt, chủ thể ấm),
// tương phản + tách màu nóng-lạnh (bóng xanh lạnh, sáng cam ấm), bokeh theo độ sâu, sóng xung kích méo hình, hạt phim. Mọi tham số theo PRESET cảnh.
// Dùng trong shot: "dienanh": "chieu-ta"  hoặc  {"preset": "dem-trang", "tuong_phan": 1.2, "dof": {"nv": "vl", "mo": 1.4}, "bloom": {"manh": 1.2}}
// Tắt hẳn (giữ hình cũ): "dienanh": false
import { THREE, V, clamp, lerp, deg } from './core.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';

// ---------- PRESET CẢNH ----------
// key = nắng chính (nhân), fill = trời (nhân), rim = đèn ngược sau chủ thể (màu, mạnh), vien = viền fresnel trên nhân vật (MToon),
// bong = màu pha vào vùng tối nhân vật (shade), suong = sương chiều sâu {mau, dac, tu}, nen = tách nền {lanh, nhat, toi},
// tach = tách màu {bong: rgb, sang: rgb, can: cân}, tp = tương phản, bh = bão hoà, phoi = phơi sáng, bloom = {manh, nguong, rong}, tia = god rays
export const PRESET = {
  'chieu-ta': { may_bong: 0.35, troi: [0.5, 0.62, 1.0], keyNv: 0.6, phoi: 1.05, tm: 'agx', tp: 1.22, bh: 1.12, key: 1.35, fill: 0.75, rim: [0xffb070, 1.6], vien: [0.55, 0.35, 0.18, 3.2], bong: [0.62, 0.66, 0.9],
    suong: { mau: [0.55, 0.62, 0.85], dac: 0.018, tu: 9, max: 0.55 }, nen: { lanh: 0.55, nhat: 0.18, toi: 0.08 }, tach: { bong: [0.012, 0.03, 0.06], sang: [0.06, 0.03, -0.012], can: 0.5 },
    bloom: { manh: 0.55, nguong: 1.3, rong: 0.55 }, tia: 0.55, gian: 0.03, vignette: 0.42 },
  'hoang-hon': { troi: [0.5, 0.5, 0.95], phoi: 1.0, tm: 'agx', tp: 1.25, bh: 1.05, keyNv: 0.7, key: 1.3, fill: 0.8, rim: [0xff8a5a, 1.8], vien: [0.6, 0.3, 0.2, 3.0], bong: [0.55, 0.55, 0.85],
    suong: { mau: [0.45, 0.42, 0.7], dac: 0.02, tu: 8, max: 0.6 }, nen: { lanh: 0.4, nhat: 0.2, toi: 0.12 }, tach: { bong: [0.018, 0.012, 0.072], sang: [0.072, 0.024, -0.018], can: 0.45 },
    bloom: { manh: 0.65, nguong: 1.3, rong: 0.6 }, tia: 0.45, gian: 0.03, vignette: 0.48 },
  'dem-trang': { bh_sang: 1.4, da_mau: [1, 0.86, 0.78], mat_max: 0.5, da_am: 0.06, do_max: 1.0, vet: 0.35, ao: 3.0, troi: [0.35, 0.45, 0.95], keyNv: 0.7, keyNvMau: 0xffc890, den: 0.045, troi_toi: 0.2, phoi: 0.92, tm: 'agx', tp: 1.35, bh: 1.0, key: 1.25, fill: 0.6, rim: [0x9ab8ff, 2.0], vien: [0.25, 0.35, 0.62, 3.5], bong: [0.5, 0.58, 0.95],
    suong: { mau: [0.12, 0.17, 0.32], dac: 0.03, tu: 6, max: 0.6 }, nen: { lanh: 0.3, nhat: 0.25, toi: 0.2 }, tach: { bong: [0, 0.018, 0.06], sang: [0.048, 0.03, 0], can: 0.6 },
    bloom: { manh: 0.9, nguong: 1.3, rong: 0.6 }, tia: 0.25, gian: 0.035, vignette: 0.55 },
  'hang': { da_mau: [1, 0.86, 0.78], mat_max: 0.45, da_am: 0.08, do_max: 1.0, vet: 0.25, ao: 4.5, phoi: 1.15, tm: 'agx', tp: 1.35, bh: 0.95, key: 1.5, fill: 0.5, rim: [0x9fd0ff, 1.5], vien: [0.3, 0.45, 0.55, 3.0], bong: [0.45, 0.55, 0.7],
    suong: { mau: [0.2, 0.21, 0.26], dac: 0.05, tu: 3, max: 0.6 }, nen: { lanh: 0.3, nhat: 0.3, toi: 0.3 }, tach: { bong: [0, 0.024, 0.042], sang: [0.06, 0.042, 0], can: 0.55 },
    bloom: { manh: 0.75, nguong: 1.3, rong: 0.5 }, tia: 0.9, gian: 0.035, vignette: 0.6 },
  'trong-nha': { da_mau: [1, 0.84, 0.73], mat_max: 0.52, da_am: 0.07, do_max: 1.0, vet: 0.2, ao: 4.0, phoi: 1.1, tm: 'agx', tp: 1.2, bh: 1.05, key: 1.2, fill: 0.7, rim: [0xbcd4ff, 1.3], vien: [0.35, 0.4, 0.55, 3.2], bong: [0.6, 0.62, 0.85],
    suong: { mau: [0.35, 0.3, 0.28], dac: 0.03, tu: 4, max: 0.35 }, nen: { lanh: 0.25, nhat: 0.2, toi: 0.2 }, tach: { bong: [0, 0.018, 0.048], sang: [0.06, 0.03, -0.006], can: 0.5 },
    bloom: { manh: 0.7, nguong: 1.3, rong: 0.55 }, tia: 0.55, gian: 0.03, vignette: 0.5 },
  'le-hoi': { bh_sang: 1.4, mat_max: 0.6, da_am: 0.05, do_max: 1.0, vet: 0.45, ao: 3.0, phoi: 1.1, tm: 'agx', tp: 1.2, bh: 1.2, key: 1.15, fill: 0.7, rim: [0x88aaff, 1.6], vien: [0.3, 0.38, 0.65, 3.2], bong: [0.55, 0.55, 0.9],
    suong: { mau: [0.2, 0.2, 0.38], dac: 0.022, tu: 8, max: 0.5 }, nen: { lanh: 0.3, nhat: 0.15, toi: 0.12 }, tach: { bong: [0, 0.012, 0.06], sang: [0.072, 0.03, -0.012], can: 0.5 },
    bloom: { manh: 1.0, nguong: 1.3, rong: 0.65 }, tia: 0.2, gian: 0.03, vignette: 0.5 },
  'nui-tien': { may_bong: 0.5, troi: [0.6, 0.72, 1.0], phoi: 1.05, troi_toi: 0.3, tm: 'aces', tp: 1.2, den: 0.03, bh: 1.25, key: 1.3, fill: 0.75, rim: [0xfff0d8, 1.5], vien: [0.45, 0.45, 0.4, 3.4], bong: [0.6, 0.7, 0.95],
    suong: { mau: [0.6, 0.7, 0.9], dac: 0.012, tu: 14, max: 0.45 }, nen: { lanh: 0.3, nhat: 0.15, toi: 0.0 }, tach: { bong: [0, 0.024, 0.06], sang: [0.048, 0.03, 0], can: 0.5 },
    bloom: { manh: 0.35, nguong: 1.3, rong: 0.6 }, tia: 0.35, gian: 0.03, vignette: 0.35 },
  'sang': { may_bong: 0.6, troi: [0.62, 0.74, 1.0], phoi: 1.05, troi_toi: 0.3, tm: 'aces', tp: 1.2, den: 0.03, bh: 1.22, key: 1.3, fill: 0.8, rim: [0xfff4e0, 1.3], vien: [0.4, 0.42, 0.45, 3.4], bong: [0.62, 0.7, 0.92],
    suong: { mau: [0.6, 0.7, 0.9], dac: 0.01, tu: 14, max: 0.35 }, nen: { lanh: 0.25, nhat: 0.12, toi: 0.0 }, tach: { bong: [0, 0.018, 0.048], sang: [0.042, 0.024, 0], can: 0.5 },
    bloom: { manh: 0.3, nguong: 1.3, rong: 0.5 }, tia: 0.3, gian: 0.03, vignette: 0.35 },
  // tuyết ban ngày (lượt 14): bóng tuyết xanh lạnh, trời sẫm hơn tuyết, bớt phơi để tuyết còn khối (không trắng xoá)
  'tuyet': { may_bong: 0.4, troi: [0.5, 0.62, 1.0], phoi: 0.9, tm: 'agx', tp: 1.3, den: 0.03, bh: 1.15, key: 1.25, fill: 0.7, troi_toi: 0.4, mat_max: 0.75, muc_xam: 0.34, do_max: 1.0,
    rim: [0xfff0dc, 1.2], vien: [0.35, 0.42, 0.55, 3.2], bong: [0.5, 0.6, 1.0], keyNv: 0.6,
    suong: { mau: [0.7, 0.78, 0.92], dac: 0.014, tu: 10, max: 0.35 }, nen: { lanh: 0.3, nhat: 0.1, toi: 0.05 }, tach: { bong: [-0.03, 0.03, 0.12], sang: [0.05, 0.025, -0.02], can: 0.55 },
    bloom: { manh: 0.2, nguong: 1.6, rong: 0.5 }, tia: 0.2, gian: 0.03, vignette: 0.4 },
  // khu nhà/ sân/ vườn ban ngày (Mac chỉnh tay 78 cảnh tập 13–17 → thành preset)
  'ban-ngay': { may_bong: 0.6, mat_max: 0.72, troi: [0.62, 0.74, 1.0], phoi: 1.0, troi_toi: 0.3, tm: 'agx', tp: 1.24, den: 0.026, bh: 1.35, key: 1.3, fill: 1.08, rim: [0xfff4e0, 1.3], vien: [0.4, 0.42, 0.45, 3.4], bong: [0.62, 0.7, 0.92],
    suong: { mau: [0.6, 0.7, 0.9], dac: 0.01, tu: 14, max: 0.35 }, nen: { lanh: 0.3, nhat: 0.14, toi: 0.07 }, tach: { bong: [-0.012, 0.025, 0.07], sang: [0.05, 0.028, -0.01], can: 0.5 },
    bloom: { manh: 0.25, nguong: 1.3, rong: 0.5 }, tia: 0.3, gian: 0.03, vignette: 0.42 },
  'suong-som': { phoi: 1.02, tm: 'agx', tp: 1.12, bh: 0.95, key: 1.2, fill: 0.85, rim: [0xfff0dc, 1.4], vien: [0.45, 0.45, 0.45, 3.0], bong: [0.65, 0.72, 0.9],
    suong: { mau: [0.78, 0.82, 0.88], dac: 0.03, tu: 5, max: 0.75 }, nen: { lanh: 0.2, nhat: 0.2, toi: 0.0 }, tach: { bong: [0, 0.018, 0.042], sang: [0.042, 0.024, 0], can: 0.5 },
    bloom: { manh: 0.5, nguong: 1.3, rong: 0.7 }, tia: 0.75, gian: 0.03, vignette: 0.35 },
  'tran-dau': { da_am: 0.04, vet: 0.4, keyNv: 0.45, phoi: 1.0, tm: 'aces', tp: 1.32, bh: 1.05, key: 1.4, fill: 0.55, rim: [0xa8c8ff, 2.0], vien: [0.35, 0.45, 0.75, 3.0], bong: [0.5, 0.55, 0.85],
    suong: { mau: [0.25, 0.3, 0.45], dac: 0.02, tu: 8, max: 0.55 }, nen: { lanh: 0.3, nhat: 0.35, toi: 0.18 }, tach: { bong: [0, 0.018, 0.06], sang: [0.06, 0.024, -0.012], can: 0.5 },
    bloom: { manh: 0.7, nguong: 1.3, rong: 0.6 }, tia: 0.4, gian: 0.035, vignette: 0.55 },
  'may-xam': { da_mau: [1, 0.92, 0.85], da_am: 0.05, phoi: 1.0, tm: 'agx', tp: 1.28, den: 0.035, bh: 1.05, key: 1.2, fill: 0.75, troi_toi: 0.35, mat_max: 0.6, troi: [0.55, 0.62, 0.8], rim: [0xdde6ff, 1.4], vien: [0.38, 0.44, 0.55, 3.2], bong: [0.55, 0.62, 0.85],
    suong: { mau: [0.5, 0.58, 0.7], dac: 0.018, tu: 9, max: 0.45 }, nen: { lanh: 0.3, nhat: 0.15, toi: 0.1 }, tach: { bong: [-0.02, 0.03, 0.09], sang: [0.045, 0.022, -0.012], can: 0.5 },
    bloom: { manh: 0.35, nguong: 1.3, rong: 0.5 }, tia: 0.15, gian: 0.035, vignette: 0.5 }, // trời âm u kiểu điện ảnh: lam thép lạnh, tương phản, da ấm (lượt 29)
};
// chọn preset theo giờ + bối cảnh khi shot không ghi
export function tuChonPreset(gio, boicanh = '', tuyet = false) {
  if (tuyet && !/dem|chang-vang|hoang-hon/.test(gio)) return 'tuyet';
  if (/hang|day-vuc|hoc-|mat-that/.test(boicanh)) return 'hang';
  if (/trong-nha|trong-xe|dai-dien|lo-ren|dan-phong|kho-|phong/.test(boicanh)) return /dem/.test(gio) ? 'dem-trang' : 'trong-nha';
  if (/dem/.test(gio)) return 'dem-trang';
  if (gio === 'chang-vang' || gio === 'hoang-hon') return 'hoang-hon';
  if (gio === 'sang-suong') return 'suong-som';
  if (gio === 'may-xam') return 'may-xam';
  if (/hnp-khu|chinh-vien|vuon-thuoc|nha-|lang|cho-|quang-truong|san-|bai-khao|dai-trach|bac-da|dinh-nui|vach-vuc|thuong-tung/.test(boicanh) && /trua|sang/.test(gio)) return 'ban-ngay'; // khu nhà ban ngày: không cháy mặt, nền không đen
  if (/bien-may|dinh-nui|cong-nui|tren-may|dai-trach|vach-vuc|bac-da|kiem-linh|bai-khao-hach|hnp|nui/.test(boicanh)) return gio === 'chieu' ? 'chieu-ta' : 'nui-tien';
  if (gio === 'chieu') return 'chieu-ta';
  if (gio === 'trua') return 'ban-ngay';
  return 'sang';
}
const hexRGB = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
function tron(a, b) { // gộp sâu 1 tầng
  const o = { ...a }; for (const k of Object.keys(b || {})) o[k] = (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object' && !Array.isArray(a[k])) ? { ...a[k], ...b[k] } : b[k];
  return o;
}
// tên tham số tiếng Việt thân thiện cho người viết shot
const BI_DANH = { tuong_phan: 'tp', bao_hoa: 'bh', phoi_sang: 'phoi', tia_sang: 'tia', hat: 'gian' };

// ---------- SHADER ----------
const VS = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`;
const FS_TIA = `// tia sáng (god rays): lấy vùng sáng ở xa (trời/ khe sáng), nhoè toả tâm về phía mặt trời
uniform sampler2D tMau, tSau; uniform vec2 tam; uniform float manh, nguong, near, far; varying vec2 vUv;
float sauTuyen(float z){ float n = z*2.-1.; return 2.*near*far/(far+near-n*(far-near)); }
float mat(vec2 uv){ if (uv.x<0.||uv.y<0.||uv.x>1.||uv.y>1.) return 0.; float d = sauTuyen(texture2D(tSau, uv).r); vec3 c = texture2D(tMau, uv).rgb; float L = dot(c, vec3(.2126,.7152,.0722));
  float g = exp(-length((uv - tam)*vec2(1.78, 1.))*2.6); return smoothstep(nguong, nguong*2.2, L) * smoothstep(25., 90., d) * g; }
void main(){ vec2 d = (vUv - tam) * (1./48.) * .9; vec2 uv = vUv; float a = 0., w = 1.; float j = fract(sin(dot(vUv, vec2(12.9898,78.233)))*43758.5453);
  uv -= d*j; for (int i=0;i<48;i++){ a += mat(uv)*w; w *= .965; uv -= d; }
  gl_FragColor = vec4(vec3(a/48.*manh), 1.); }`;
const FS_VET = `// vệt loé ngang kiểu ống anamorphic: gom điểm rất sáng (đèn, phép, mặt trời) rồi kéo dài theo chiều ngang
uniform sampler2D tMau; uniform vec2 res; uniform float nguong; varying vec2 vUv;
void main(){ vec3 s = vec3(0.); float ws = 0.; for (int i=-24;i<=24;i++){ float x = float(i); float w = exp(-abs(x)/9.); vec3 c = texture2D(tMau, vUv + vec2(x*6./res.x, 0.)).rgb; if (!(dot(c, vec3(1.)) < 1e4) || !(dot(c, vec3(1.)) >= 0.)) continue; /* điểm hỏng số (NaN/vô cực) kéo thành vệt đen ngang */ float L = dot(c, vec3(.2126,.7152,.0722)); s += c*max(L - nguong, 0.)/max(L, 1e-3)*w; ws += w; }
  gl_FragColor = vec4(s/ws*16., 1.); }`;
const FS_DO = `// đo sáng: log độ chói (mã hoá 0..1) vùng giữa khung, trọng số giữa nặng hơn
uniform sampler2D tMau; varying vec2 vUv; void main(){ vec3 c = vec3(0.); for (int i=0;i<4;i++) for (int j=0;j<4;j++) c += texture2D(tMau, vUv + (vec2(float(i), float(j)) - 1.5)/vec2(128., 72.)).rgb; c /= 16.;
  float L = max(dot(c, vec3(.2126,.7152,.0722)), 1e-4); gl_FragColor = vec4(clamp((log2(L) + 10.)/14., 0., 1.), 0., 0., 1.); }`;
const FS_CHAM = `// chấm màu cuối
uniform sampler2D tMau, tSau, tTia, tVet; uniform float vetManh; uniform vec3 vetMau; uniform vec2 res; uniform float near, far, phoi, tp, bh, tmKieu, gian, khung, tiaManh;
uniform vec3 tachBong, tachSang, suongMau, tiaMau; uniform float tachCan, suongDac, suongTu, suongMax, nenLanh, nenNhat, nenToi, nenTu;
uniform float denDiem, troiToi, bhSang, troiGiu, daGiu; uniform mat4 invProj, invView; uniform float mayBong, mayT; uniform float dofTieu, dofMo, dofBat; uniform vec4 song[4]; uniform float songN; varying vec2 vUv;
float sauTuyen(float z){ float n = z*2.-1.; return 2.*near*far/(far+near-n*(far-near)); }
float h12(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h12(i), h12(i+vec2(1.,0.)), f.x), mix(h12(i+vec2(0.,1.)), h12(i+vec2(1.,1.)), f.x), f.y); }
float fbm2(vec2 p){ float f = 0., a = .5; for (int i=0;i<4;i++){ f += a*vn(p); p = p*2.02 + 3.1; a *= .5; } return f; }
vec3 agx(vec3 c){ // AgX (Troy Sobotka / three.js), chuẩn sRGB
  const mat3 I = mat3(0.856627153315983,0.137318972929847,0.11189821299995,0.0951212405381588,0.761241990602591,0.0767994186031903,0.0482516061458583,0.101439036467562,0.811302368396859);
  const mat3 O = mat3(1.1271005818144368,-0.1413297634984383,-0.14132976349843826,-0.11060664309660323,1.157823702216272,-0.11060664309660294,-0.016493938717834573,-0.016493938717834257,1.2519364065950405);
  c = I*c; c = max(c, 1e-10); c = clamp(log2(c), -12.47393, 4.026069); c = (c + 12.47393)/16.49999;
  vec3 x2 = c*c, x4 = x2*x2; c = 15.5*x4*x2 - 40.14*x4*c + 31.96*x4 - 6.868*x2*c + 0.4298*x2 + 0.1191*c - 0.00232;
  c = O*c; return clamp(pow(max(c,0.), vec3(2.2)), 0., 1.); }
vec3 aces(vec3 c){ c *= .6; return clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14), 0., 1.); }
vec3 toSRGB(vec3 c){ return mix(c*12.92, 1.055*pow(c, vec3(1./2.4)) - .055, step(.0031308, c)); }
void main(){
  vec2 uv = vUv;
  // sóng xung kích: vòng méo hình toả ra từ điểm va chạm
  for (int i=0;i<4;i++){ if (float(i) >= songN) break; vec4 s = song[i]; vec2 q = (uv - s.xy)*vec2(res.x/res.y, 1.); float r = length(q);
    float band = exp(-pow((r - s.z)/ (0.045 + s.z*.12), 2.)); uv -= normalize(q + 1e-5)*vec2(res.y/res.x, 1.)*band*s.w*.035; }
  float z = texture2D(tSau, uv).r; float d = sauTuyen(z); bool troi = z > .9999;
  vec3 c = texture2D(tMau, uv).rgb; if (!(dot(c, vec3(1.)) < 1e4)) c = texture2D(tMau, uv + 2./res).rgb;
  // V7 mặt nạ da (phim-my-thuat 03/01): điểm ảnh gần máy có màu gốc kiểu da (R > G > B rõ, đủ sáng) → bớt nhuộm lạnh ở bước tách tông + ấm nhẹ. "da_giu"
  float Lc = dot(c, vec3(.2126,.7152,.0722)); float daMask = troi ? 0. : smoothstep(.015, .07, c.r - c.b) * smoothstep(-.01, .03, c.g - c.b) * (1. - smoothstep(1.0, 1.12, c.g / max(c.r, 1e-4))) * smoothstep(.02, .1, Lc) * (1. - smoothstep(nenTu * 1.3, nenTu * 2.6 + 2., d)) * daGiu;
  // bokeh theo độ sâu (gom mẫu đĩa vàng, trọng số theo CoC từng mẫu để chủ thể không lem ra nền)
  if (dofBat > .5) {
    float coc = clamp(abs(d - dofTieu)/max(d, .1) * dofMo * 18., 0., 8.) * (d < dofTieu ? .5 : 1.); if (troi) coc = 8.*min(dofMo, 1.); /* 03/01 'xoá phông quá đà': nhoè tối đa 8 px (trước 14), tiền cảnh mờ một nửa — hậu cảnh vẫn nhận ra */
    if (coc > .6) { vec3 s = c; float ws = 1.; float ga = 2.39996; vec2 px = 1./res;
      for (int i=1;i<40;i++){ float fi = float(i); float rr = sqrt(fi/40.)*coc; vec2 o = vec2(cos(fi*ga), sin(fi*ga))*rr*px; vec2 u2 = uv + o;
        float z2 = texture2D(tSau, u2).r; float d2 = sauTuyen(z2); float c2 = clamp(abs(d2 - dofTieu)/max(d2,.1)*dofMo*18., 0., 8.); if (z2 > .9999) c2 = 8.;
        float w = smoothstep(rr - 1., rr + .5, c2); vec3 m = texture2D(tMau, u2).rgb; float L = dot(m, vec3(.3,.6,.1)); w *= 1. + smoothstep(1., 3., L)*2.; s += m*w; ws += w; }
      c = s/ws; }
  }
  // tia sáng
  float cheTia = troi ? 1. : smoothstep(nenTu*1.3, nenTu*3.5 + 4., d)*.85 + .15; // nhân vật đứng trước nắng: tia chỉ viền quanh, không phủ mặt
  c += texture2D(tTia, vUv).rgb * tiaMau * tiaManh * cheTia;
  c += texture2D(tVet, vUv).rgb * vetMau * vetManh;
  // bóng mây trôi trên mặt đất (tái dựng vị trí thế giới từ độ sâu): loang sáng-tối chậm, vùng bóng hơi lạnh
  if (mayBong > .001 && !troi) { vec4 vp = invProj*vec4(vUv*2.-1., z*2.-1., 1.); vp /= vp.w; vec3 wp = (invView*vp).xyz;
    float sh = smoothstep(.42, .62, fbm2(wp.xz*.03 + vec2(mayT*.012, mayT*.005))) * (1. - smoothstep(60., 140., d));
    c *= 1. - sh*mayBong*.38; c = mix(c, c*vec3(.9,.96,1.12), sh*mayBong*.6); }
  // sương chiều sâu (phối cảnh khí quyển): xa dần pha màu sương lạnh
  if (!troi) { float f = (1. - exp(-max(d - suongTu, 0.)*suongDac)) * suongMax; f *= mix(.22, 1., clamp(texture2D(tMau, uv).a, 0., 1.)); /* vật ghi alpha 0 (núi đen) gần như không ăn sương */ c = mix(c, suongMau * (0.35 + 0.65*dot(c, vec3(.33))/max(dot(suongMau, vec3(.33)), .05)) * .9, f);
    // tách nền: phía sau chủ thể lạnh hơn, nhạt hơn, tối hơn → chủ thể nổi
    float b = smoothstep(nenTu*1.15, nenTu*2.6 + 2., d); float L0 = dot(c, vec3(.2126,.7152,.0722));
    c = mix(c, vec3(L0), b*nenNhat); c *= 1. - b*nenToi; c = mix(c, c*vec3(.86,.95,1.18), b*nenLanh); }
  c *= phoi * (1. - troiToi*smoothstep(.45, 1., vUv.y)*(troi ? 1. : .55));
  if (troi && troiGiu > 0.) { float Ls = dot(c, vec3(.2126,.7152,.0722)); c /= 1. + max(Ls - .62, 0.) * troiGiu * 1.6; Ls = dot(c, vec3(.2126,.7152,.0722)); c = max(mix(vec3(Ls), c, 1. + troiGiu * 1.1), 0.); } // giữ trời: phơi sáng theo mặt đẩy trời sát chân trời cháy xám trắng sau lưng cận mặt → nén điểm sáng + trả lại màu xanh ("troi_giu")
  float mxP = max(c.r, max(c.g, c.b)), chP = (mxP - min(c.r, min(c.g, c.b)))/max(mxP, 1e-4); // độ bão hoà trước tone mapping
  c = tmKieu < .5 ? agx(c) : aces(c);
  { float Lt = dot(c, vec3(.2126,.7152,.0722)); c = max(mix(vec3(Lt), c, 1. + bhSang*chP*chP*smoothstep(.25, .85, Lt)), 0.); } // giữ màu đèn/ lửa/ phép: AgX làm nhạt điểm sáng bão hoà thành trắng
  c = toSRGB(c);
  // tách màu: bóng lạnh, sáng ấm
  float L = dot(c, vec3(.2126,.7152,.0722)); float wb = 1. - smoothstep(0., tachCan, L), wh = smoothstep(tachCan, 1., L);
  c += tachBong*wb*(1. - daMask*0.8) + tachSang*wh; c = mix(c, c*vec3(1.05, 1.0, 0.93), daMask*0.6);
  // tương phản đường cong S quanh 0.42
  c = clamp((c - denDiem)/(1. - denDiem), 0., 1.); vec3 s = c - .42; c = .42 + s*tp; c = mix(c, smoothstep(0., 1., c), (tp - 1.)*.6);
  L = dot(c, vec3(.2126,.7152,.0722)); c = mix(vec3(L), c, bh);
  c += (h12(vUv*res + khung*7.13) - .5) * gian;
  gl_FragColor = vec4(clamp(c, 0., 1.), 1.);
}`;

// matcap ánh lụa: nền đen, vệt sáng mềm chéo trên-trái + viền mảnh dưới (cộng thêm, không làm tối)
let _mcLua = null;
// loại vải: anh = ánh matcap viền (0 = mờ), vien = hệ số viền sáng MToon, vienMu = độ gắt fresnel (cao = chỉ sát mép), vienTron = trộn viền với ánh sáng, toony = độ gắt chuyển sáng-tối (thấp = mềm như vải), dich = lệch bóng, nep = nhân màu bóng, soi = số sợi/ UV, det = độ rõ vân dệt, bien = loang màu
export const VAI_LOAI = {
  tho: { anh: 0, vien: 0.22, vienMu: 2.6, vienTron: 0.7, toony: 0.62, dich: -0.12, nep: 0.82, soi: 900, det: 0.07, bien: 0.07 },   // vải thô/ cotton (mặc định)
  day: { anh: 0, vien: 0.14, vienMu: 2.4, vienTron: 0.7, toony: 0.6, dich: -0.15, nep: 0.78, soi: 600, det: 0.12, bien: 0.1 },    // đay/ gai/ áo vải rách
  lua: { anh: 0.1, vien: 0.32, vienMu: 3.2, vienTron: 0.6, toony: 0.7, dich: -0.08, nep: 0.86, soi: 1600, det: 0.03, bien: 0.04 }, // lụa/ gấm: ánh rất nhẹ, mềm, chỉ ở viền
};
export const doanVai = ma => /tien-nhan|vuong-trac|truong-lao|chuong-mon|cong-chua|thieu-gia|hoang-|lieu-mi|nguyen-anh|tu-do-nam|phac-nam|ma-truong|ly-truong|mat-lanh|hong-dieu|tien-tu|cung-chu|dai-truong/.test(ma || '') ? 'lua' : /rach|an-may|dan-lang|tap-dich|nong|tieu-phu/.test(ma || '') ? 'day' : 'tho';
let _mcVien; function matcapVien() { if (_mcVien) return _mcVien; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 40, 64, 64, 64); gr.addColorStop(0, '#000'); gr.addColorStop(0.72, '#000'); gr.addColorStop(0.92, '#555'); gr.addColorStop(1, '#888'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); _mcVien = new THREE.CanvasTexture(c); _mcVien.colorSpace = THREE.SRGBColorSpace; return _mcVien; } // ánh chỉ ở mép (sheen vải), giữa tối
function matcapLua() { if (_mcLua) return _mcLua; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, 128, 128);
  let gr = g.createRadialGradient(46, 40, 2, 46, 40, 46); gr.addColorStop(0, 'rgba(255,255,255,0.95)'); gr.addColorStop(0.45, 'rgba(255,255,255,0.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.save(); g.translate(46, 40); g.rotate(-0.6); g.scale(1.6, 0.7); g.translate(-46, -40); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); g.restore();
  gr = g.createRadialGradient(64, 64, 52, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(0.8, 'rgba(255,255,255,0.18)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 64, 128, 64);
  _mcLua = new THREE.CanvasTexture(c); _mcLua.colorSpace = THREE.SRGBColorSpace; return _mcLua; }

// ---------- lớp DienAnh ----------
export class DienAnh {
  // k: khung (renderer, scene, camera), cfg: S.dienanh, ngu: {gio, boicanh}
  constructor(k, cfg, ngu = {}) {
    this.k = k; const W = k.W, H = k.H;
    let c = typeof cfg === 'string' ? { preset: cfg } : (cfg || {});
    for (const [a, b] of Object.entries(BI_DANH)) if (c[a] != null) c = { ...c, [b]: c[a] };
    // bộ chỉnh tay 'ban-ngay' cũ của Mac dán sẵn ở nhiều shot → nhường preset (ban-ngay/ tuyết mới)
    if (c.mat_max === 0.72 && c.fill === 1.25 && c.tp === 1.17) { c = { ...c }; for (const k of ['tm', 'tp', 'bh', 'fill', 'mat_max', 'den', 'bloom']) delete c[k]; } // bộ chỉnh tay 'ban-ngay' dán sẵn → nhường preset tuyết
    const ten = c.preset || tuChonPreset(ngu.gio, ngu.boicanh, ngu.tuyet); this.ten = ten;
    this.p = tron(PRESET[ten] || PRESET.sang, c); const p = this.p;
    if (c.bloom?.manh != null) p.bloom = { ...p.bloom, ...c.bloom };
    const r = k.renderer; r.toneMapping = THREE.NoToneMapping;
    r.shadowMap.type = THREE.PCFShadowMap;
    const dt = new THREE.DepthTexture(W, H); dt.type = THREE.UnsignedIntType;
    this.rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: c.msaa ?? 4, depthTexture: dt, depthBuffer: true });
    this.rt.texture.colorSpace = THREE.LinearSRGBColorSpace;
    this.bloom = new UnrealBloomPass(new THREE.Vector2(W, H), p.bloom.manh, p.bloom.rong, p.bloom.nguong);
    const tw = Math.max(2, W >> 1), th = Math.max(2, H >> 1);
    this.rtTia = new THREE.WebGLRenderTarget(tw, th, { type: THREE.HalfFloatType });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.quad.frustumCulled = false;
    this.cam2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.sc2 = new THREE.Scene(); this.sc2.add(this.quad);
    this.mTia = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_TIA, depthTest: false, depthWrite: false,
      uniforms: { tMau: { value: null }, tSau: { value: dt }, tam: { value: new THREE.Vector2(0.5, 0.8) }, manh: { value: 1 }, nguong: { value: 0.9 }, near: { value: 0.05 }, far: { value: 400 } } });
    this.rtVet = new THREE.WebGLRenderTarget(Math.max(2, W >> 2), Math.max(2, H >> 2), { type: THREE.HalfFloatType });
    this.mVet = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_VET, depthTest: false, depthWrite: false, uniforms: { tMau: { value: null }, res: { value: new THREE.Vector2(W, H) }, nguong: { value: 2.0 } } });
    this.rtDo = new THREE.WebGLRenderTarget(32, 18); this.bufDo = new Uint8Array(32 * 18 * 4); this.phoiTD = 1;
    this.mDo = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_DO, depthTest: false, depthWrite: false, uniforms: { tMau: { value: null } } });
    const s = p.suong, n = p.nen, t = p.tach;
    this.mCham = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_CHAM, depthTest: false, depthWrite: false,
      uniforms: { tMau: { value: null }, tSau: { value: dt }, tTia: { value: this.rtTia.texture }, tVet: { value: null }, vetManh: { value: 0 }, vetMau: { value: new THREE.Vector3(0.55, 0.7, 1.0) }, res: { value: new THREE.Vector2(W, H) }, near: { value: 0.05 }, far: { value: 400 },
        phoi: { value: p.phoi }, tp: { value: p.tp }, bh: { value: p.bh }, tmKieu: { value: p.tm === 'aces' ? 1 : 0 }, gian: { value: p.gian ?? 0.03 }, denDiem: { value: p.den ?? 0.025 }, troiToi: { value: p.troi_toi ?? 0.12 }, daGiu: { value: p.da_giu ?? (/dem|hang/.test(ten) ? 0.6 : 0.25) }, troiGiu: { value: k.khongGiuTroi && p.troi_giu == null ? 0 : p.troi_giu ?? (/dem|hang|trong-nha/.test(ten) ? 0 : 0.6) }, bhSang: { value: p.bh_sang ?? 0.9 }, invProj: { value: new THREE.Matrix4() }, invView: { value: new THREE.Matrix4() }, mayBong: { value: p.may_bong ?? 0 }, mayT: { value: 0 }, khung: { value: 0 },
        tiaManh: { value: 0 }, tiaMau: { value: new THREE.Vector3(1, 0.85, 0.65) },
        tachBong: { value: new THREE.Vector3(...t.bong) }, tachSang: { value: new THREE.Vector3(...t.sang) }, tachCan: { value: t.can },
        suongMau: { value: new THREE.Vector3(...s.mau) }, suongDac: { value: s.dac }, suongTu: { value: s.tu }, suongMax: { value: s.max },
        nenLanh: { value: n.lanh }, nenNhat: { value: n.nhat }, nenToi: { value: n.toi }, nenTu: { value: 6 },
        dofTieu: { value: 5 }, dofMo: { value: 0 }, dofBat: { value: 0 }, song: { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, songN: { value: 0 } } });
    this.song = []; // [{t, vi:Vector3, manh, toc}]
    this.aoManh = c.ao === false ? 0 : (typeof c.ao === 'number' ? c.ao : (p.ao ?? 2.5));
  }
  // che khuất môi trường N8AO (CC0): góc tường–đất, chân đồ vật, nếp áo tối lại → khối rõ. Thiếu gói n8ao (chưa npm i) thì tự bỏ qua.
  async khoiAO() {
    if (!this.aoManh) return;
    try { const { N8AOPass } = await import('n8ao'); const k = this.k;
      this.ao = new N8AOPass(k.scene, k.camera, k.W, k.H); this.ao.autosetGamma = false;
      Object.assign(this.ao.configuration, { aoRadius: 0.9, distanceFalloff: 1.0, intensity: this.aoManh, aoSamples: 16, denoiseSamples: 8, denoiseRadius: 12, halfRes: true, gammaCorrection: false, color: new THREE.Color(0x140c24) });
      // dùng thẳng ảnh đã khử răng cưa (MSAA) trong this.rt; để gói tự vẽ lại cảnh thì mất khử răng cưa (viền tóc/ áo thành chấm vụn) và tốn thêm một lượt vẽ
      this.ao.configuration.autoRenderBeauty = false; this.ao.beautyRenderTarget.dispose(); this.ao.beautyRenderTarget = this.rt; if (this.ao.depthCopyPass) this.ao.depthCopyPass.material.uniforms.depthTexture.value = this.rt.depthTexture;
      this.rtAO = new THREE.WebGLRenderTarget(k.W, k.H, { type: THREE.HalfFloatType }); this.rtAO.texture.colorSpace = THREE.LinearSRGBColorSpace;
    } catch (e) { console.warn('KIEM: không nạp được n8ao (chạy npm i trong thu-3d) → bỏ AO: ' + e.message); this.ao = null; }
  }

  // ---- ánh sáng 3 điểm + vật liệu nhân vật (gọi 1 lần sau khi dựng bối cảnh + nạp nhân vật) ----
  dungAnhSang(AS, NV, ngoai = true) {
    const p = this.p, sc = this.k.scene; this.AS = AS;
    AS.sun.intensity *= p.key; AS.sun.castShadow = true; AS.sun.shadow.mapSize.set(2048, 2048); AS.sun.shadow.radius = 3; AS.sun.shadow.normalBias = 0.06; /* 0.02 để lại sọc chéo trên mặt khuất sáng */ AS.sun.shadow.blurSamples = 12;
    this._sunOff = AS.sun.position.clone().sub(AS.sun.target.position); this._sunTam = AS.sun.target.position.clone();
    const troi = new THREE.Color(...(p.troi || p.bong)); // ánh trời (fill) lạnh, đất hắt ấm → vùng tối lạnh, vùng nắng ấm: tương phản nóng-lạnh
    sc.traverse(o => { if (o.isHemisphereLight) { o.intensity *= p.fill; o.color.lerp(troi, p.troi_tron ?? 0.8); o.groundColor.multiplyScalar(0.8); } });
    // đèn ngược (rim): sau chủ thể, đối diện máy, hơi cao → viền sáng tách nhân vật khỏi nền
    this.rim = new THREE.DirectionalLight(p.rim[0], p.rim[1] * 0.45); this.rim.userData.khongTinh = 1; sc.add(this.rim); sc.add(this.rim.target);
    // đèn key phụ cho nhân vật (như đèn phim trường): rọi hẹp từ phía mặt xa máy (short lighting) → mặt có khối sáng/ tối rõ, không phẳng
    this.keyNv = new THREE.SpotLight(p.keyNvMau ?? new THREE.Color(0xfff2e6).lerp(AS.sun.color, 0.45).getHex(), 1, 0, deg(16), 0.9, 2); this.keyNv.userData.khongTinh = 1; this.keyNv.castShadow = false; sc.add(this.keyNv); sc.add(this.keyNv.target);
    const [vr, vg, vb, vp] = p.vien;
    for (const nv of Object.values(NV)) nv.vrm.scene.traverse(m => { if (!m.isMesh) return; for (const x of [].concat(m.material)) {
      if (x.parametricRimColorFactor) { x.parametricRimColorFactor.setRGB(vr, vg, vb); x.parametricRimColorFactor.multiplyScalar(0.8); x.parametricRimFresnelPowerFactor = vp + 2.5; x.parametricRimLiftFactor = 0.0; x.rimLightingMixFactor = 0.35; }
      // vải (lượt 27): ánh lụa mềm theo hướng nhìn (matcap MToon, cộng như viền, nhuốm màu áo) → áo có độ bóng + khối theo nếp, không còn nhựa phẳng
      // VẢI (phim-my-thuat 02/01/2027, chủ dự án: "bóng như giấy bóng"): bỏ ánh lụa matcap lượt 27. Theo loại vải (VAI_LOAI): thô/ đay MỜ hẳn (không matcap, viền sáng rất nhẹ, chuyển bóng mềm),
      // lụa/ gấm ánh rất nhẹ CHỈ ở viền (sheen vải). Mọi loại: vân dệt mịn + biến thiên màu nhẹ + nếp tối (bóng đổ trong nếp sâu hơn). Loại: nv.loaiVai (shot "vai": "lua"|"tho"|"day") hoặc đoán theo vai.
      // BƯỚC NHẢY 1b: tóc — chuyển bóng mềm hơn + dải ánh sợi (anisotropic giả) vòng quanh đầu, bẻ theo sợi dọc, nhuốm màu tóc, theo ánh sáng. Chỉnh/ tắt: "dienanh": {"toc_anh": 1 | 0}
      if (/HAIR/i.test(x.name || '') && !x.userData._toc && (p.toc_anh ?? 1) > 0 && x.isShaderMaterial) { x.userData._toc = 1; const ta = p.toc_anh ?? 1; if (x.shadingToonyFactor != null) x.shadingToonyFactor = Math.min(x.shadingToonyFactor, 0.6);
        const cu = x.onBeforeCompile, ck = x.customProgramCacheKey?.bind(x);
        x.onBeforeCompile = (sh, r) => { cu?.call(x, sh, r); if (!sh.fragmentShader.includes('// #include <envmap_fragment>')) return;
          if (p.toc_gi !== false) { const [ki, kd] = p.toc_gi || [0.65, 1.3]; sh.fragmentShader = sh.fragmentShader.replace('vec3 col = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;', `vec3 col = reflectedLight.directDiffuse * ${kd.toFixed(3)} + reflectedLight.indirectDiffuse * ${ki.toFixed(3)};`); } // tóc có khối theo đèn chính (như da/ áo). "toc_gi": [gián, trực] | false
          sh.fragmentShader = sh.fragmentShader.replace('// #include <envmap_fragment>', `{ vec3 nV = normalize(normal); float band = exp(-pow((nV.y - 0.42) / 0.13, 2.0)) * (1.0 - 0.6 * abs(nV.x)) * step(0.0, nV.z);
            float soi = 0.55 + 0.45 * sin(uv.x * 420.0 + sin(uv.y * 37.0) * 3.0) * sin(uv.x * 157.0 + 1.3); float L = dot(col, vec3(0.3, 0.59, 0.11));
            col += (col * 3.0 + vec3(0.32, 0.32, 0.36)) * band * soi * ${ta.toFixed(3)} * clamp(L * 8.0, 0.45, 1.0); } // ánh sợi tóc
  // #include <envmap_fragment>`); };
        x.customProgramCacheKey = () => (ck ? ck() : '') + 'toc' + ta; x.needsUpdate = true; }
      if (/CLOTH|Tops|Bottoms|huku/i.test(x.name || '') && !x.userData._vai) { x.userData._vai = 1; const L = VAI_LOAI[nv.loaiVai || doanVai(nv.ma)] || VAI_LOAI.tho;
        if (x.matcapFactor) { if (L.anh > 0) { x.matcapTexture = matcapVien(); const c0 = (x.color || new THREE.Color(1, 1, 1)).clone(); const mx = Math.max(c0.r, c0.g, c0.b, 0.05); x.matcapFactor.setRGB(0.5 + 0.5 * c0.r / mx, 0.5 + 0.5 * c0.g / mx, 0.5 + 0.5 * c0.b / mx).multiplyScalar(L.anh); } else x.matcapFactor.setRGB(0, 0, 0); }
        if (x.parametricRimColorFactor) { const cv = (x.color || new THREE.Color(1, 1, 1)).clone(); const sang = Math.max(cv.r, cv.g, cv.b); x.parametricRimColorFactor.copy(cv.lerp(new THREE.Color(1, 1, 1), sang < 0.15 ? 0.55 : 0.3)).multiplyScalar(L.vien * (sang < 0.15 ? 1.6 : 1)); x.parametricRimFresnelPowerFactor = L.vienMu; if (x.parametricRimLiftFactor != null) x.parametricRimLiftFactor = 0; } // sheen vải: fresnel RỘNG + yếu + màu vải pha sáng (vải đen được sheen xám mềm → hiện nếp, khối)
        if (x.rimLightingMixFactor != null) x.rimLightingMixFactor = L.vienTron;
        if (x.shadingToonyFactor != null) x.shadingToonyFactor = L.toony; if (x.shadingShiftFactor != null) x.shadingShiftFactor = Math.min(x.shadingShiftFactor, L.dich);
        if (x.shadeColorFactor) x.shadeColorFactor.multiplyScalar(L.nep); // nếp/ mặt khuất tối hơn → khối vải
        const cu = x.onBeforeCompile, ck = x.customProgramCacheKey?.bind(x);
        x.onBeforeCompile = (sh, r) => { cu?.call(x, sh, r); if (!sh.fragmentShader.includes('// #include <alphamap_fragment>')) return;
          if (p.vai_gi !== false) { const [ki, kd] = p.vai_gi || [0.7, 1.25]; sh.fragmentShader = sh.fragmentShader.replace('vec3 col = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;', `vec3 col = reflectedLight.directDiffuse * ${kd.toFixed(3)} + reflectedLight.indirectDiffuse * ${ki.toFixed(3)};`); } // áo có khối theo đèn chính (như da, nhẹ hơn). "vai_gi": [gián, trực] | false
          sh.fragmentShader = sh.fragmentShader.replace('// #include <alphamap_fragment>', `{ vec2 q = uv * ${L.soi.toFixed(1)}; float w = 0.5 + 0.5 * sin(q.x * 6.2832) * sin(q.y * 6.2832); float sx = fract(sin(dot(floor(q * 0.5), vec2(12.9898, 78.233))) * 43758.5453);
            vec2 g = uv * 7.0; float bt = sin(g.x * 3.1 + sin(g.y * 2.3) * 1.7) * sin(g.y * 2.7 + sin(g.x * 1.9)) * 0.5 + 0.5;
            diffuseColor.rgb *= 1.0 + ${L.det.toFixed(3)} * (w - 0.5) + ${(L.det * 0.5).toFixed(3)} * (sx - 0.5) + ${L.bien.toFixed(3)} * (bt - 0.5); } // vân dệt + sợi không đều + loang màu
  // #include <alphamap_fragment>`); };
        x.customProgramCacheKey = () => (ck ? ck() : '') + 'vai' + L.soi + L.det + L.bien; x.needsUpdate = true; }
      const da = /SKIN|_FACE|FaceMouth/i.test(x.name || m.name || ''); // da mặt/ thân: giữ ấm, không nhuộm lạnh (hết mặt xanh lục/ tím tái trong hang, đêm)
      if (x.shadeColorFactor && !x.userData._daBong) { x.userData._daBong = 1;
        if (da) { x.shadeColorFactor.lerp(new THREE.Color(0.95, 0.72, 0.68).multiply(x.color || new THREE.Color(1, 1, 1)), 0.35); if (x.emissive) { x.emissive.add(new THREE.Color(1, 0.72, 0.6).multiplyScalar(p.da_am ?? 0.03)); } if (x.parametricRimColorFactor) x.parametricRimColorFactor.multiplyScalar(0.6); if (x.color) x.color.multiply(new THREE.Color(...(p.da_mau || [1, 0.95, 0.9]))); }
        else x.shadeColorFactor.multiply(new THREE.Color(...p.bong));
        // BƯỚC NHẢY 1a (phim-my-thuat 02/01/2027): da bán tả thực — chuyển sáng-tối mềm (toony thấp), bóng da đỏ ấm (tán xạ dưới da giả). Chỉnh: "dienanh": {"da_mem": 0.78} (1 = toon gắt cũ)
        // 03/01 chủ dự án: bản toony 0,42 làm da "bóng như đánh bóng/ mài" → giữ độ gắt gần cũ (2 tầng rõ, giữ chi tiết mặt), chỉ thêm chút ấm ở vùng tối; da MỜ: viền sáng da giảm còn 0,25, không cộng ánh
        // BƯỚC NHẢY mục 2a (phim-my-thuat 03/01): da nhân vật bị ánh môi trường (indirect) tô gần hết → mặt phẳng. Giảm ánh gián tiếp, tăng ánh trực tiếp cho da → đèn chính chếch tạo khối. "da_gi": [gián tiếp, trực tiếp] (mặc định [0.55, 1.45]; [1,1] = cũ)
        if (da && x.isShaderMaterial && !x.userData._daGi && (p.da_gi?.[0] ?? 0.55) !== 1) { x.userData._daGi = 1; const [ki, kd] = p.da_gi || [0.55, 1.45]; const cu = x.onBeforeCompile, ck = x.customProgramCacheKey?.bind(x);
          x.onBeforeCompile = (sh, r) => { cu?.call(x, sh, r); sh.fragmentShader = sh.fragmentShader.replace('vec3 col = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;', `vec3 col = reflectedLight.directDiffuse * ${kd.toFixed(3)} + reflectedLight.indirectDiffuse * ${ki.toFixed(3)};`); };
          x.customProgramCacheKey = () => (ck ? ck() : '') + 'dagi' + ki + kd; x.needsUpdate = true; }
        if (da && x.shadingToonyFactor != null) { x.shadingToonyFactor = Math.min(x.shadingToonyFactor, p.da_mem ?? 0.78); x.shadeColorFactor.lerp(new THREE.Color(0.9, 0.58, 0.52).multiply(x.color || new THREE.Color(1, 1, 1)), 0.12); if (x.parametricRimColorFactor) x.parametricRimColorFactor.multiplyScalar(0.42); if (x.matcapFactor) x.matcapFactor.setRGB(0, 0, 0); }
        if (x.shadingShiftFactor != null) x.shadingShiftFactor = Math.min(x.shadingShiftFactor, -0.05); }
    } });
  }

  // ---- mỗi khung: theo chủ thể (bóng đổ ôm sát, đèn ngược, tiêu cự) ----
  capNhat(t, frame, o = {}) {
    const k = this.k, cam = k.camera, p = this.p;
    const tam = o.tam || this._sunTam || V(); // điểm chủ thể (ngực nhân vật chính)
    this._tamMat = o.tam ? o.tam.clone().add(V(0, 0.5, 0)) : null;
    if (this.AS && this._sunOff) { const s = this.AS.sun; s.target.position.copy(tam); s.position.copy(tam).addScaledVector(this._sunOff.clone().normalize(), 45); const d = Math.max(10, Math.min(20, (o.xaMay || 6) * 1.6));
      Object.assign(s.shadow.camera, { left: -d, right: d, top: d, bottom: -d, near: 1, far: 110 }); s.shadow.camera.updateProjectionMatrix(); }
    if (this.rim) { const f = V(0, 0, -1).applyQuaternion(cam.quaternion); f.y = 0; f.normalize(); const r = V(1, 0, 0).applyQuaternion(cam.quaternion);
      this.rim.target.position.copy(tam); this.rim.position.copy(tam).addScaledVector(f, 8).add(V(0, 4, 0)).addScaledVector(r, (o.rimBen ?? 1) * 1.5); }
    if (this.keyNv) { const kn = p.keyNv ?? 0.7; this.keyNv.visible = !!(o.nv && kn > 0);
      if (this.keyNv.visible) { const H = o.nv.diem('dau'); const c = cam.position.clone().sub(H); c.y = 0; const L = c.length() || 1; c.normalize();
        const fs = V(Math.sin(o.nv.root.rotation.y), 0, Math.cos(o.nv.root.rotation.y)); const lat = V(c.z, 0, -c.x); const ben = lat.dot(fs) >= 0 ? 1 : -1; // phía mặt quay về (xa máy)
        const a = deg(p.keyGoc ?? 60) * ben; const dir = V(c.x * Math.cos(a) + c.z * Math.sin(a), 0, -c.x * Math.sin(a) + c.z * Math.cos(a));
        const dd = 3.2; this.keyNv.position.copy(H).addScaledVector(dir, dd).add(V(0, 1.4, 0)); this.keyNv.target.position.copy(H).add(V(0, -0.35, 0));
        this.keyNv.intensity = kn * (dd * dd + 1.96) * 1.1; } }
    const u = this.mCham.uniforms; u.khung.value = frame; u.invProj.value.copy(cam.projectionMatrixInverse); u.invView.value.copy(cam.matrixWorld); u.mayT.value = t; u.near.value = cam.near; u.far.value = cam.far;
    u.nenTu.value = o.xaMay ?? 6;
    const dof = o.dof; if (dof && dof.mo > 0) { u.dofBat.value = 1; u.dofTieu.value = dof.tieu; u.dofMo.value = Math.min(dof.mo, this.p.dof_max ?? 0.45); } /* trần chung: shot ghi dof cao cũng chỉ tới 0,45 ("dienanh": {"dof_max"}) */ else u.dofBat.value = 0;
  }

  // chuẩn hoá vật liệu ShaderMaterial tự viết (trời, hạt, vệt): trước đây ghi thẳng giá trị màn hình sRGB → nay dựng HDR tuyến tính nên đổi về tuyến tính
  _tuyenTinh() {
    const van = this.p.van ?? 1; const vt = /dem/.test(this.k.gio || '') ? (this.p.vien_trang ?? 0.5) : (this.p.vien_trang || 0);
    this.k.scene.traverse(o => { const ms = o.material ? [].concat(o.material) : []; for (const m of ms) {
      // vân chi tiết theo vị trí thế giới cho bề mặt bối cảnh (toon): loang lớn ~4 m + vân nhỏ ~0,5 m → hết mặt phẳng nhựa, hết nhoè texture kéo dãn
      if (van > 0 && m && m.isMeshToonMaterial && !m.userData._van && !o.isSkinnedMesh && !o.isInstancedMesh && !m.transparent) { m.userData._van = 1; const cu = m.onBeforeCompile;
        m.onBeforeCompile = (sh, r) => { cu?.call(m, sh, r);
          sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>
varying vec3 vWpV;`).replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
vWpV = (modelMatrix*vec4(transformed,1.)).xyz;`);
          sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWpV; float hV(vec3 p){ p = fract(p*.3183099 + .1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float nV(vec3 x){ vec3 i = floor(x), f = fract(x); f = f*f*(3.-2.*f); return mix(mix(mix(hV(i), hV(i+vec3(1,0,0)), f.x), mix(hV(i+vec3(0,1,0)), hV(i+vec3(1,1,0)), f.x), f.y), mix(mix(hV(i+vec3(0,0,1)), hV(i+vec3(1,0,1)), f.x), mix(hV(i+vec3(0,1,1)), hV(i+vec3(1,1,1)), f.x), f.y), f.z); }`)
            .replace('#include <map_fragment>', `#include <map_fragment>
{ float vl = nV(vWpV*.25)*.6 + nV(vWpV*.6)*.4; float vn = nV(vWpV*2.1)*.6 + nV(vWpV*5.3)*.4; diffuseColor.rgb *= 1. + ${(0.3 * van).toFixed(3)}*(vl - .5) + ${(0.16 * van).toFixed(3)}*(vn - .5); }`); };
        m.customProgramCacheKey = () => 'van' + van + (cu ? cu.toString() : ''); /* kèm mã riêng (sọc hổ…), không thì dùng nhầm chương trình của vật khác */ m.needsUpdate = true; }
      // N13 viền trăng đêm: fresnel lạnh trên mặt đứng của vật tĩnh (cây, xe, lều, nhà) → tán cây đêm có khối thay vì mảng đen; mặt ngang (đất, mái bằng) không sáng. "vien_trang": 0 tắt
      if (vt > 0 && m && m.isMeshToonMaterial && !m.userData._vt && !o.isSkinnedMesh && !m.transparent) { m.userData._vt = 1; const cu2 = m.onBeforeCompile, ck = m.customProgramCacheKey;
        m.onBeforeCompile = (sh, r) => { cu2?.call(m, sh, r); sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `{ vec3 nW = normalize((vec4(normal, 0.) * viewMatrix).xyz); float fr = pow(1. - clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.), 2.5);
  outgoingLight += vec3(.42, .52, .82) * fr * smoothstep(.8, .25, abs(nW.y)) * ${vt.toFixed(3)}; }
#include <opaque_fragment>`); };
        m.customProgramCacheKey = () => (ck ? ck.call(m) : '') + 'vt' + vt; m.needsUpdate = true; }
      if (!m || m.userData._tt || !(m.isShaderMaterial) || m.isRawShaderMaterial || m.isMToonMaterial || /MToon/.test(m.type || '') || m.uniforms?.litFactor) continue;
      m.userData._tt = 1; const sang = m.blending === THREE.AdditiveBlending ? (this.p.hat_sang ?? 1.5) : 1.0;
      m.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace(/}\s*$/, `  gl_FragColor.rgb = pow(max(gl_FragColor.rgb, 0.), vec3(2.2)) * ${sang.toFixed(2)};\n}`); };
      m.customProgramCacheKey = () => 'tt' + sang; m.needsUpdate = true; } });
  }

  // sóng xung kích: goi khi va chạm (shot: "hk": {"song": [[giây, [x,y,z], mạnh, tốc]]})
  themSong(t0, vi, manh = 1, toc = 1.2) { this.song.push({ t0, vi: vi.isVector3 ? vi : V(...vi), manh, toc }); }

  ve(t, frame) {
    const k = this.k, r = k.renderer, cam = k.camera, p = this.p;
    this._tuyenTinh();
    r.setRenderTarget(this.rt); r.clear(); r.render(k.scene, cam);
    let mau = this.rt; if (this.ao) { this.ao.render(r, this.rtAO, this.rt); mau = this.rtAO; }
    // bloom cộng thẳng vào rt (UnrealBloomPass dùng độc lập: readBuffer = rt)
    // ngược nắng: mặt trời nằm sát sau chủ thể trên màn hình → tự hạ tia, bloom, phơi sáng (hết phủ trắng mặt)
    let kng = 1; if (this.AS && this._tamMat && p.nguoc_nang !== false) { const sd = (this.AS.g?.sunDir ? V(...this.AS.g.sunDir).normalize() : this._sunOff.clone().normalize()); const f0 = V(0, 0, -1).applyQuaternion(cam.quaternion);
      if (f0.dot(sd) > 0.15) { const sp = cam.position.clone().addScaledVector(sd, 200).project(cam), hp = this._tamMat.clone().project(cam); const a = cam.aspect || 1.78; kng = clamp(Math.hypot((sp.x - hp.x) * a, sp.y - hp.y) / 0.9); kng = kng * kng * (3 - 2 * kng); } }
    this.kng = kng;
    if (p.bloom.manh > 0) { this.bloom.strength = p.bloom.manh * (0.2 + 0.8 * kng); this.bloom.threshold = p.bloom.nguong; this.bloom.radius = p.bloom.rong; this.bloom.render(r, null, mau, 0, false); }
    // tia sáng: tâm = mặt trời/ trăng chiếu lên màn hình (chỉ khi ở trước máy)
    const tiaManh = p.tia ?? 0; const u = this.mCham.uniforms; u.tiaManh.value = 0;
    if (tiaManh > 0 && this.AS) { const sd = (this.AS.g?.sunDir ? V(...this.AS.g.sunDir).normalize() : this._sunOff.clone().normalize()); const sp = cam.position.clone().addScaledVector(sd, 200).project(cam);
      const f = V(0, 0, -1).applyQuaternion(cam.quaternion); const truoc = f.dot(sd);
      if (truoc > -0.1) { this.mTia.uniforms.tam.value.set(sp.x * 0.5 + 0.5, sp.y * 0.5 + 0.5); this.mTia.uniforms.tMau.value = mau.texture; this.mTia.uniforms.near.value = cam.near; this.mTia.uniforms.far.value = cam.far;
        this.mTia.uniforms.manh.value = 2.2; this.mTia.uniforms.nguong.value = 0.55; this.quad.material = this.mTia; r.setRenderTarget(this.rtTia); r.render(this.sc2, this.cam2);
        const lech = Math.hypot(sp.x, sp.y); u.tiaManh.value = tiaManh * clamp((truoc + 0.1) / 0.5) * clamp(1.8 - lech * 0.6) * kng * kng; u.tiaMau.value.set(...hexRGB(this.AS.sun.color.getHex())).multiplyScalar(1.2); } }
    // sóng
    let n = 0; for (const s of this.song) { const dt = t - s.t0; if (dt < 0 || dt > 1.2 / s.toc || n >= 4) continue; const q = s.vi.clone().project(cam); if (q.z > 1) continue;
      u.song.value[n++].set(q.x * 0.5 + 0.5, q.y * 0.5 + 0.5, dt * s.toc * 0.9, s.manh * (1 - dt * s.toc / 1.2)); }
    u.songN.value = n;
    const vm = p.vet ?? 0; u.vetManh.value = vm; u.tVet.value = this.rtVet.texture;
    if (vm > 0) { this.mVet.uniforms.tMau.value = mau.texture; this.mVet.uniforms.nguong.value = p.vet_nguong ?? 1.5; this.quad.material = this.mVet; r.setRenderTarget(this.rtVet); r.render(this.sc2, this.cam2); }
    // đo sáng tự động (như máy quay thật): kéo trung bình về độ xám 18%, giữ vùng sáng không cháy; mượt theo khung, cắt cảnh thì nhảy ngay
    if (p.do_sang !== false) { this.mDo.uniforms.tMau.value = mau.texture; this.quad.material = this.mDo; r.setRenderTarget(this.rtDo); r.render(this.sc2, this.cam2); r.readRenderTargetPixels(this.rtDo, 0, 0, 32, 18, this.bufDo);
      const Ls = []; let sum = 0, ws = 0; for (let y = 0; y < 18; y++) for (let x = 0; x < 32; x++) { const v = this.bufDo[(y * 32 + x) * 4] / 255 * 14 - 10; const w = 1 - 0.6 * Math.hypot((x - 15.5) / 16, (y - 8.5) / 9); sum += v * w; ws += w; Ls.push(v); }
      Ls.sort((a, b) => a - b); const tb = Math.pow(2, sum / ws), p95 = Math.pow(2, Ls[Math.floor(Ls.length * 0.95)]);
      const mx = p.muc_xam ?? 0.2; let kp = Math.pow(mx / Math.max(tb, 1e-3), (p.do_manh ?? 0.35) * (tb > mx ? (p.do_ha ?? 0.35) : 1)); // bất đối xứng: cảnh sáng (tuyết, bia trắng, trời mây) chỉ hạ nhẹ → không xám bạc if (p95 * kp > 2.5) kp *= Math.pow(2.5 / (p95 * kp), 0.5);
      // ưu tiên mặt chủ thể (như đo sáng điểm vào mặt): mặt không vượt ngưỡng → da còn khối sáng-tối, không trắng bệch
      if (this._tamMat) { const q = this._tamMat.clone().add(V(0, 0.05, 0)).project(cam); if (q.z < 1 && Math.abs(q.x) < 1 && Math.abs(q.y) < 1) { const cx = Math.round((q.x * 0.5 + 0.5) * 31), cy = Math.round((q.y * 0.5 + 0.5) * 17); let lm = 0, nm = 0;
        for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const x = cx + dx, y = cy + dy; if (x < 0 || y < 0 || x > 31 || y > 17) continue; lm = Math.max(lm, Math.pow(2, this.bufDo[(y * 32 + x) * 4] / 255 * 14 - 10)); nm++; }
        const mm = (p.mat_max ?? 0.85) / p.phoi; if (nm && lm * kp > mm) kp = mm / lm; } }
      kp = clamp(kp, p.do_min ?? 0.6, p.do_max ?? 1.3); this.phoiTD = this.cat || this._daDo === undefined ? kp : lerp(this.phoiTD, kp, 0.12); this._daDo = 1; }
    u.phoi.value = p.phoi * (this.phoiTD || 1) * (0.88 + 0.12 * kng);
    u.tMau.value = mau.texture; this.quad.material = this.mCham; r.setRenderTarget(null); r.render(this.sc2, this.cam2);
  }
}

// ---------- tiện ích cho shot.html ----------
// chủ thể khung hình: người đang nói (ưu tiên), không thì nhân vật chính gần tâm khung nhất
export function chuThe(cam, NV, defs, LINES, tt) {
  const noi = LINES.find(l => tt >= l.at && tt <= l.at + (l.dur || 2));
  if (noi && NV[noi.nv]?.vrm.scene.visible) { const q = NV[noi.nv].diem('dau'); const s = q.clone().project(cam); if (Math.abs(s.x) < 1 && Math.abs(s.y) < 1 && s.z < 1) return { id: noi.nv, p: q }; }
  let best = null, bd = 1e9;
  for (const [id, d] of Object.entries(defs)) { if (d.nen) continue; const nv = NV[id]; if (!nv || !nv.vrm.scene.visible) continue; const q = nv.diem('dau'); const s = q.clone().project(cam); if (s.z > 1 || Math.abs(s.x) > 1.1 || Math.abs(s.y) > 1.1) continue;
    const sc = Math.hypot(s.x, s.y) * 3 + q.distanceTo(cam.position) * 0.1; if (sc < bd) { bd = sc; best = { id, p: q }; } }
  return best;
}

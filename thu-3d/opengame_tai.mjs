// Tải động tác/ mô hình từ OpenGame Game Character Database theo opengame_ds.json → thu-3d/tai-ve/opengame/ (đã chặn trong .gitignore).
// GIẤY PHÉP CẤM PHÂN PHỐI LẠI: tệp tải về chỉ dùng trên máy render, không commit, không đưa lên Releases, không gửi đi.
// Dùng: node opengame_tai.mjs            (tải những gì còn thiếu)
//       node opengame_tai.mjs --nv       (tải cả mô hình nhân vật/ sinh vật trong danh sách, mỗi tệp 4–12 MB)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.dirname(fileURLToPath(import.meta.url)), OUT = path.join(ROOT, 'tai-ve', 'opengame'), API = 'https://characters.opengame.io/v1';
const DS = JSON.parse(fs.readFileSync(path.join(ROOT, 'opengame_ds.json'), 'utf8')), NV = process.argv.includes('--nv');
fs.mkdirSync(path.join(OUT, 'anim'), { recursive: true }); fs.mkdirSync(path.join(OUT, 'nv'), { recursive: true });
const layJSON = async u => { const r = await fetch(u); if (!r.ok) throw new Error(r.status + ' ' + u); return r.json(); };
async function tai(url, dich) { if (fs.existsSync(dich) && fs.statSync(dich).size > 1000) return 'có sẵn'; const r = await fetch(url); if (!r.ok) throw new Error(r.status + ' ' + url); fs.writeFileSync(dich, Buffer.from(await r.arrayBuffer())); return (fs.statSync(dich).size / 1024).toFixed(0) + ' KB'; }
// danh sách động tác (chia trang 50)
let ds = []; for (let o = 0; ; o += 50) { const j = await layJSON(`${API}/animations?offset=${o}&limit=50`); ds = ds.concat(j.results); if (ds.length >= j.total || !j.results.length) break; }
const theoId = Object.fromEntries(ds.map(a => [a.id, a])); let ok = 0, loi = 0;
for (const id of DS.dong_tac) { const a = theoId[id]; if (!a) { console.log('thiếu trong kho:', id); loi++; continue; }
  try { console.log(id, await tai(a.glb, path.join(OUT, 'anim', id + '.glb'))); ok++; } catch (e) { console.log('LỖI', id, e.message); loi++; } }
fs.writeFileSync(path.join(OUT, 'anim', '_ds.json'), JSON.stringify(Object.fromEntries(DS.dong_tac.filter(i => theoId[i]).map(i => [i, { giay: theoId[i].seconds, lap: theoId[i].loops }]))));
if (NV) for (const id of DS.nhan_vat) { try { const c = await layJSON(`${API}/characters/${id}`); const u = c.model?.glb || c.model; console.log(id, await tai(u, path.join(OUT, 'nv', id + '.glb'))); } catch (e) { console.log('LỖI', id, e.message); loi++; } }
console.log(`XONG: ${ok} động tác, ${loi} lỗi → ${OUT}`);

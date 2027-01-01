const fs=require('fs');const b=fs.readFileSync(process.argv[2]);const len=b.readUInt32LE(12);const j=JSON.parse(b.slice(20,20+len).toString());
const v=j.extensions.VRMC_vrm||j.extensions.VRM;console.log(JSON.stringify(v.meta,null,1));
console.log('expr',Object.keys(v.expressions?.preset||{}),'mats',j.materials.map(m=>m.name).join(','));
console.log('nodes',j.nodes.length);

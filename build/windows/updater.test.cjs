'use strict';
/* Runs the compiled updater against a small fake app and a local web server.
   AUTOSYNC_UPDATER is the path of "AutoSync updater.exe". */
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const http=require('node:http');
const crypto=require('node:crypto');
const {spawn}=require('node:child_process');
const windows=process.platform==='win32',skip=!process.env.AUTOSYNC_UPDATER&&'AUTOSYNC_UPDATER is not set';
const crcTable=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n>>>0;});
const crc=b=>{let c=~0;for(const x of b)c=crcTable[(c^x)&255]^(c>>>8);return ~c>>>0;};
// An uncompressed ZIP; names use backslashes, as PowerShell's Compress-Archive writes them.
function zip(files){
 const parts=[],central=[];let at=0;
 for(const [name,text] of Object.entries(files)){
  const n=Buffer.from(('AutoSync-v9-Windows-Portable/'+name).replaceAll('/','\\')),d=Buffer.from(text),h=Buffer.alloc(26);
  h.writeUInt16LE(20,0);h.writeUInt16LE(33,8);h.writeUInt32LE(crc(d),10);h.writeUInt32LE(d.length,14);h.writeUInt32LE(d.length,18);h.writeUInt16LE(n.length,22);
  const offset=Buffer.alloc(14);offset.writeUInt32LE(at,10);
  parts.push(Buffer.from('PK\x03\x04'),h,n,d);central.push(Buffer.from('PK\x01\x02\x14\x00','latin1'),h,offset,n);at+=30+n.length+d.length;
 }
 const c=Buffer.concat(central),end=Buffer.alloc(22);end.write('PK\x05\x06','latin1');
 end.writeUInt16LE(Object.keys(files).length,8);end.writeUInt16LE(Object.keys(files).length,10);end.writeUInt32LE(c.length,12);end.writeUInt32LE(at,16);
 return Buffer.concat([...parts,c,end]);
}
const app=v=>({'AutoSync.exe':'app '+v,'resources/app.asar':'ui '+v,'resources/engine/autosync.py':'engine '+v,'resources/python/python.exe':'python '+v});
const read=(dir,name)=>fs.readFileSync(path.join(dir,name),'utf8');
async function run(body,{sha,lock}={}){
 const dir=path.join(fs.mkdtempSync(path.join(os.tmpdir(),'autosync-updater-')),"AutoSync é (test)");
 for(const [name,text] of Object.entries({...app('old'),'AutoSync Reports/mine.txt':'keep','resources/python/Lib/site-packages/ai.py':'keep'})){
  fs.mkdirSync(path.dirname(path.join(dir,name)),{recursive:true});fs.writeFileSync(path.join(dir,name),text);
 }
 fs.copyFileSync(process.env.AUTOSYNC_UPDATER,path.join(dir,'AutoSync updater.exe'));
 const server=http.createServer((_q,r)=>{r.setHeader('Content-Length',body.length);r.end(body);});
 await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
 const undo=lock?.(dir),exe=path.join(dir,'AutoSync updater.exe');
 const args=['--pid','0','--dir',dir,'--url','http://127.0.0.1:'+server.address().port+'/a.zip','--size',String(body.length),
  '--sha256',sha||crypto.createHash('sha256').update(body).digest('hex'),'--version','v9','--nostart','1'];
 const child=windows?spawn(exe,args):spawn('mono',[exe,...args]);
 const code=await new Promise((ok,no)=>{child.on('error',no);child.on('close',ok);});
 undo?.();server.close();
 return {dir,code,log:read(dir,'update/updater.log')};
}
const isOld=r=>{for(const [name,text] of Object.entries(app('old')))assert.equal(read(r.dir,name),text,r.log);assert.ok(!fs.existsSync(path.join(r.dir,'update/done')));};

test('installs the new version, itself included, and keeps other files',{skip,timeout:60000},async()=>{
 const r=await run(zip({...app('new'),'AutoSync updater.exe':'new updater','resources/engine/added.py':'added'}));
 assert.equal(r.code,0,r.log);
 for(const [name,text] of Object.entries({...app('new'),'AutoSync updater.exe':'new updater','resources/engine/added.py':'added','AutoSync Reports/mine.txt':'keep','resources/python/Lib/site-packages/ai.py':'keep','update/done':'v9'}))assert.equal(read(r.dir,name),text,r.log);
 assert.ok(!fs.existsSync(path.join(r.dir,'update/new')));assert.ok(!fs.existsSync(path.join(r.dir,'update/update.zip')));
});
test('changes nothing when the download does not match its checksum',{skip,timeout:60000},async()=>{
 const r=await run(zip(app('new')),{sha:'0'.repeat(64)});assert.equal(r.code,1);assert.match(r.log,/damaged/);isOld(r);
});
test('changes nothing when the ZIP is not AutoSync',{skip,timeout:60000},async()=>{
 const r=await run(zip({'AutoSync.exe':'app new'}));assert.equal(r.code,1);assert.match(r.log,/does not contain AutoSync/);isOld(r);
});
test('refuses a ZIP that writes outside the app folder',{skip,timeout:60000},async()=>{
 const r=await run(zip({...app('new'),'../../../outside.txt':'bad'}));assert.equal(r.code,1);assert.match(r.log,/not valid/);isOld(r);
});
test('puts the old version back when installing fails part way',{skip,timeout:90000},async()=>{
 // A file where the new version needs a folder: fails after other files were replaced.
 const r=await run(zip({...app('new'),'zz/file.txt':'new'}),{lock:dir=>{fs.writeFileSync(path.join(dir,'zz'),'mine');}});
 assert.equal(r.code,1);assert.match(r.log,/restoring/);isOld(r);assert.equal(read(r.dir,'zz'),'mine');
});

'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const {EventEmitter}=require('node:events');
const {checkForUpdate,isNewer,startUpdater,cleanUp,UPDATER}=require('./update.cjs');
const sha='a'.repeat(64);
const release=(extra={},asset={})=>async()=>({ok:true,json:async()=>({tag_name:'v1.5.0',draft:false,prerelease:false,...extra,
 assets:[{name:'notes.txt'},{name:'AutoSync-v1.5.0-Windows-Portable.zip',size:5,digest:'sha256:'+sha,browser_download_url:'https://github.com/EVA0111/AutoSync/releases/download/v1.5.0/AutoSync-v1.5.0-Windows-Portable.zip',...asset}]})});

test('versions compare by number, not as text',()=>{
 for(const [a,b] of [['v1.4.10','1.4.9'],['v1.10.0','1.9.9'],['v2.0','1.99.99'],['1.4.5','v1.4.4']]){assert.ok(isNewer(a,b));assert.ok(!isNewer(b,a));}
 for(const same of [['v1.4.4','1.4.4'],['v1.4','1.4.0'],['nightly','1.4.4'],['v1.5.0-beta','1.4.4']])assert.ok(!isNewer(...same));
});
test('finds the portable ZIP of a newer release',async()=>{
 const info=await checkForUpdate('1.4.4',release());
 assert.deepEqual([info.newer,info.current,info.latest,info.asset.sha256],[true,'v1.4.4','v1.5.0',sha]);
 assert.equal((await checkForUpdate('1.5.0',release())).newer,false);
 assert.equal((await checkForUpdate('1.4.4',release({prerelease:true}))).newer,false);
});
test('refuses files without a checksum or from another address',async()=>{
 assert.equal((await checkForUpdate('1.4.4',release({},{digest:null}))).asset,null);
 assert.equal((await checkForUpdate('1.4.4',release({},{browser_download_url:'https://example.com/x.zip'}))).asset,null);
 await assert.rejects(checkForUpdate('1.4.4',async()=>({ok:false,status:403})),/403/);
});
test('starts the updater with the checked file, and cleans up after it',async()=>{
 const folder=fs.mkdtempSync(path.join(os.tmpdir(),'autosync-update-'));
 try{
  const info=await checkForUpdate('1.4.4',release());
  assert.throws(()=>startUpdater(folder,info),/cannot update itself/);
  fs.writeFileSync(path.join(folder,UPDATER),'');
  assert.throws(()=>startUpdater(folder,{...info,newer:false}),/no newer/);
  let call;
  await startUpdater(folder,info,(exe,args)=>{call=[exe,args];const c=new EventEmitter();c.unref=()=>{};process.nextTick(()=>c.emit('spawn'));return c;});
  assert.equal(call[0],path.join(folder,UPDATER));
  for(const [key,value] of [['--sha256',sha],['--dir',folder],['--version','v1.5.0']])assert.equal(call[1][call[1].indexOf(key)+1],value);
  const old=path.join(folder,'update','old');fs.mkdirSync(old,{recursive:true});fs.writeFileSync(path.join(old,'x'),'');
  await cleanUp(folder);assert.ok(fs.existsSync(old),'kept until an update has finished');
  fs.writeFileSync(path.join(folder,'update','done'),'');await cleanUp(folder);assert.ok(!fs.existsSync(old));
 }finally{fs.rmSync(folder,{recursive:true,force:true});}
});

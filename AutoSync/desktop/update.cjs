'use strict';
/* Updates: asks GitHub for the latest release, and hands the install to "AutoSync updater.exe"
   (build/windows/updater.cs), which waits for this app to close. One request; nothing about the
   user or their files is sent. */
const fs=require('node:fs');
const path=require('node:path');
const {spawn}=require('node:child_process');
const API='https://api.github.com/repos/EVA0111/AutoSync/releases/latest';
const DOWNLOADS='https://github.com/EVA0111/AutoSync/releases/download/';
const PAGE='https://github.com/EVA0111/AutoSync/releases/latest';
const UPDATER='AutoSync updater.exe';
const numbers=v=>{const m=/^v?(\d+)\.(\d+)(?:\.(\d+))?$/.exec(String(v||'').trim());return m?[1,2,3].map(i=>Number(m[i]||0)):null;};
function isNewer(latest,current){
 const a=numbers(latest),b=numbers(current);if(!a||!b)return false;
 for(let i=0;i<3;i++)if(a[i]!==b[i])return a[i]>b[i];
 return false;
}
async function checkForUpdate(current,fetch){
 const response=await fetch(API,{headers:{Accept:'application/vnd.github+json','User-Agent':'AutoSync'},signal:AbortSignal.timeout(20000)});
 if(!response.ok)throw Error('GitHub answered with error '+response.status+'.');
 const release=await response.json();
 const file=(release.assets||[]).find(a=>/^AutoSync-v[\d.]+-Windows-Portable\.zip$/.test(a.name));
 const sha256=/^sha256:([0-9a-f]{64})$/i.exec(file?.digest||'')?.[1];
 const usable=file&&sha256&&String(file.browser_download_url).startsWith(DOWNLOADS);
 return {current:'v'+String(current).replace(/^v/,''),latest:String(release.tag_name),newer:!release.draft&&!release.prerelease&&isNewer(release.tag_name,current),
  asset:usable?{url:file.browser_download_url,size:Number(file.size)||0,sha256}:null};
}
// What the finished updater could not remove itself: the previous version's files, its own among them.
async function cleanUp(folder){
 const dir=path.join(folder,'update');
 if(!fs.existsSync(path.join(dir,'done')))return;
 await fs.promises.rm(path.join(dir,'old'),{recursive:true,force:true,maxRetries:5,retryDelay:500});
 await fs.promises.rm(path.join(dir,'done'),{force:true});
}
function startUpdater(folder,update,start=spawn){
 if(!update?.newer||!update.asset)throw Error('There is no newer version to install.');
 const exe=path.join(folder,UPDATER);
 if(!fs.existsSync(exe))throw Error('This copy cannot update itself. Download the new version from GitHub.');
 const probe=path.join(folder,'.update-test');
 try{fs.writeFileSync(probe,'');fs.rmSync(probe);}catch{throw Error('AutoSync cannot write to its own folder. Move it to a folder such as Documents, then try again.');}
 const {url,size,sha256}=update.asset;
 return new Promise((resolve,reject)=>{
  const child=start(exe,['--pid',String(process.pid),'--dir',folder,'--url',url,'--size',String(size),'--sha256',sha256,'--version',update.latest],{detached:true,stdio:'ignore',cwd:folder});
  child.once('error',e=>reject(Error('Could not start the updater: '+e.message)));
  child.once('spawn',()=>{child.unref();resolve(true);});
 });
}
module.exports={checkForUpdate,isNewer,startUpdater,cleanUp,PAGE,UPDATER};

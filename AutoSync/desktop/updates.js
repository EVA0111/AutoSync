// Updates: a card in Settings, a check at start, and a dialog when there is a newer version.
const updateGroup=settingsGroup('Updates','AutoSync asks GitHub for the latest version. Nothing about you or your files is sent.');
updateGroup.append($('pref-updates').closest('label'));
const updateRow=document.createElement('div');updateRow.className='update-row';
const updateStatus=document.createElement('span');updateStatus.id='update-status';updateStatus.setAttribute('role','status');
const updateCheck=document.createElement('button');updateCheck.id='update-check';updateCheck.textContent='Check for updates';
updateRow.append(updateCheck,updateStatus);updateGroup.append(updateRow);
const updateDialog=document.createElement('dialog');updateDialog.className='video-preview update-dialog';updateDialog.setAttribute('aria-labelledby','update-title');
updateDialog.innerHTML='<h2 id="update-title"></h2><p id="update-text"></p><p id="update-note" class="card-note"></p><div class="preview-actions"><button id="update-notes">What\'s new</button><button id="update-later">Later</button><button id="update-now" class="primary">Update now</button></div>';
document.body.append(updateDialog);
const UPDATE_LATER='autosync-update-later';
async function checkUpdates(manual){
 if(manual){updateCheck.disabled=true;updateStatus.textContent='Checking…';}
 let info;
 try{info=await window.autosync.updateCheck();}
 catch(e){if(manual)updateStatus.textContent='Could not check for updates: '+cleanError(e);return;}
 finally{updateCheck.disabled=running;}
 updateStatus.textContent=info.newer?info.latest+' is available. You have '+info.current+'.':'You have the latest version ('+info.current+').';
 if(!info.newer||(!manual&&localStorage.getItem(UPDATE_LATER)===info.latest))return;
 $('update-title').textContent='AutoSync '+info.latest+' is available';
 $('update-text').textContent='You have '+info.current+'. The download is '+Math.round((info.size||0)/1048576)+' MB.';
 $('update-note').textContent=info.canInstall?'AutoSync closes, a small window installs the update, and AutoSync opens again. Your settings and files stay.':'This copy cannot update itself. Download the new version from GitHub.';
 $('update-text').hidden=!info.size;$('update-now').hidden=!info.canInstall;$('update-now').disabled=false;
 $('update-later').onclick=()=>{localStorage.setItem(UPDATE_LATER,info.latest);updateDialog.close();};
 if(!updateDialog.open&&!document.querySelector('dialog[open]'))updateDialog.showModal();
}
// Electron puts the channel name in front of errors from the main process.
function cleanError(e){return String(e.message||e).replace(/^Error invoking remote method '[^']*': (?:\w*Error: )?/,'');}
updateCheck.onclick=()=>checkUpdates(true);
$('update-notes').onclick=()=>window.autosync.openRelease().catch(error);
$('update-now').onclick=async()=>{
 $('update-now').disabled=true;$('update-note').textContent='Starting the updater…';
 try{await window.autosync.updateRun();}catch(e){$('update-now').disabled=false;$('update-note').textContent=cleanError(e);}
};
if(prefs.updates)setTimeout(()=>{if(!running)checkUpdates(false);},4000);

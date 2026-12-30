// YouTube Studio で、題と説明文の1行目をまとめて直す（コンテンツの一覧の画面で動かす。2026-12-30）
// Q = {番号: {id, old, new, l}}（l＝説明文の先頭に足す1行）。ed(k) は1本を直して保存、runq(番号の配列) は続けて直す
// すでに直してあれば already、Studio の題が控えと違えば DIFF で、どちらも保存しない。平日12時台は NOON で止まる。stopp=true でも止まる
// タブが隠れて Chrome に捨てられると関数ごと消える。入れ直して同じ配列で流せば、済んだ分は already で飛ばす
window.zz=t=>new Promise(r=>setTimeout(r,t));window.wt=async(f,ms)=>{const e=Date.now()+ms;while(Date.now()<e){let v;try{v=f()}catch(x){}if(v)return v;await zz(250)}};
window.nm=s=>s.replace(/\u00a0/g,' ').replace(/\r/g,'').replace(/\n+/g,'\n').trim();
window.ed=async k=>{const q=Q[k];document.querySelectorAll('iframe.mm').forEach(x=>x.remove());const Z=document.createElement('iframe');Z.className='mm';Z.style.cssText='position:fixed;left:0;top:0;width:1300px;height:620px;z-index:99999;background:#222';Z.src='/video/'+q.id+'/edit';document.body.append(Z);
try{const D=()=>Z.contentDocument,T=()=>D().querySelector('#title-textarea #textbox'),S=()=>D().querySelector('#description-textarea #textbox'),V=()=>D().querySelector('ytcp-video-metadata-visibility').innerText.replace(/\s+/g,'').slice(0,12);
if(!await wt(()=>T()&&T().innerText.trim()&&S()&&V(),90000))throw 'noload';await zz(1500);if(!Z.contentWindow.location.pathname.includes(q.id))throw 'path';
const t0=nm(T().innerText),d0=nm(S().innerText),v0=V(),tn=nm(q.new),l=nm(q.l),okd=d0.startsWith(l);
if(t0==tn&&okd){ll.push(k+' already '+v0);return}
if(t0!=nm(q.old)&&t0!=tn){ll.push(k+' DIFF '+t0);return}
const put=(e,s)=>{e.focus();const w=Z.contentWindow,g=w.getSelection();g.removeAllRanges();const r=D().createRange();r.selectNodeContents(e);g.addRange(r);D().execCommand('insertText',false,s)};
if(t0!=tn)put(T(),q.new);
if(!okd){const e=S();e.focus();const g=Z.contentWindow.getSelection(),r=D().createRange();r.setStart(e,0);r.collapse(true);g.removeAllRanges();g.addRange(r);D().execCommand('insertText',false,q.l+'\n')}
await zz(800);if(nm(T().innerText)!=tn)throw 'badtitle '+T().innerText;if(nm(S().innerText)!=(okd?d0:l+'\n'+d0))throw 'baddesc '+S().innerText.slice(0,80);
const b=D().querySelector('ytcp-button#save'),off=()=>b.hasAttribute('disabled')||b.getAttribute('aria-disabled')=='true';
if(!await wt(()=>!off(),15000))throw 'nosave';b.click();if(!await wt(off,90000))throw 'notsaved';await zz(1200);
const v1=V();ll.push(k+(v1==v0?' ok ':' VIS '+v0+'>')+v1)}catch(x){ll.push(k+' ERR '+x)}finally{Z.remove()}};
window.runq=async a=>{window.stopp=false;for(const k of a){if(stopp)break;const d=new Date();if(d.getHours()==12&&d.getDay()%6){ll.push('NOON');break}await ed(k)}ll.push('DONE')};

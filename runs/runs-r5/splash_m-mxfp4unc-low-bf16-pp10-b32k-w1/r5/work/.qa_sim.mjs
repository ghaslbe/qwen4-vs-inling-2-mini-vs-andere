import fs from 'fs';
import vm from 'vm';
import {execFileSync} from 'child_process';

const base='/Users/USER/lmstudio-bench/stage2/runs-r5/splash_m-mxfp4unc-low-bf16-pp10-b32k-w1/r5/work/';
const html=fs.readFileSync(base+'index.html','utf8');
const scripts=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const body=scripts[scripts.length-1];
fs.writeFileSync(base+'.tetris_inline_check.js',body);

let syntaxDetail='ok';
try{ execFileSync(process.execPath,['--check',base+'.tetris_inline_check.js'],{stdio:'pipe'}); }
catch(e){ syntaxDetail=String(e.stderr||e.message||e); }

const calls={};
function count(k){calls[k]=(calls[k]||0)+1;}
const ctx=new Proxy({},{
  get(t,k){
    if(k==='canvas')return {width:640,height:480};
    return (...a)=>{ if(k==='fillRect'||k==='strokeRect'||k==='fillText')count(k); };
  },
  set(){return true;}
});
const listeners={keydown:[],blur:[]};
const canvasEl={getContext:()=>ctx,width:640,height:480,style:{}};
const rafQ=[];
const windowStub={
  addEventListener:(ev,fn)=>{ (listeners[ev]=listeners[ev]||[]).push(fn); },
  requestAnimationFrame:(cb)=>{ rafQ.push(cb); return rafQ.length; }
};
const documentStub={
  addEventListener:(ev,fn)=>{ (listeners[ev]=listeners[ev]||[]).push(fn); },
  getElementById:(id)=> id==='game'?canvasEl:{style:{}},
  querySelector:(s)=>canvasEl,
  querySelectorAll:()=>[]
};
const sandbox={window:windowStub,document:documentStub,console,requestAnimationFrame:windowStub.requestAnimationFrame,Math,Object,Array,Number,String,Date};
let evalErr=null;
try{ vm.createContext(sandbox); vm.runInContext(body,sandbox,{filename:'tetris_inline.js'}); }
catch(e){ evalErr=String(e&&e.stack||e); }

const findings={syntaxOk:syntaxDetail==='ok',syntaxDetail,evalErr,tProbe:null,afterSpace:null,afterEnter:null,drawOps:null};

if(!evalErr){
  const gt=vm.runInContext('window.gameTest',sandbox);
  gt.spawn('T');
  findings.tProbe={cells:gt.current().cells,ghost:gt.ghost().cells};
  if(rafQ.length) rafQ.shift()(16);
  const kd=listeners.keydown[0];
  kd({code:'Space',key:' ',repeat:false,preventDefault(){}});
  const g=vm.runInContext('window.game',sandbox);
  findings.afterSpace={score:g.score,lines:g.lines,level:g.level,gameOver:g.gameOver};
  kd({code:'Enter',key:'Enter',repeat:false,preventDefault(){}});
  findings.afterEnter={score:g.score,lines:g.lines,level:g.level,gameOver:g.gameOver};
  findings.drawOps={...calls};
} else {
  findings.drawOps={...calls};
}
console.log(JSON.stringify(findings,null,1));
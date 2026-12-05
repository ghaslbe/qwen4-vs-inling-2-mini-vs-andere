(function(){
"use strict";
var COLS=10, ROWS=18, CELL=24;
var PAL={dark:"#0f380f",mid:"#306230",light:"#8bac0f",bg:"#9bbc0f"};
var TYPES=["I","O","T","S","Z","J","L"];
var SHAPES={
  I:[[[1,0],[1,1],[1,2],[1,3]],[[0,2],[1,2],[2,2],[3,2]],[[2,0],[2,1],[2,2],[2,3]],[[0,1],[1,1],[2,1],[3,1]]],
  O:[[[0,1],[0,2],[1,1],[1,2]],[[0,1],[0,2],[1,1],[1,2]],[[0,1],[0,2],[1,1],[1,2]],[[0,1],[0,2],[1,1],[1,2]]],
  T:[[[0,1],[1,0],[1,1],[1,2]],[[0,1],[1,1],[1,2],[2,1]],[[1,0],[1,1],[1,2],[2,1]],[[0,1],[1,0],[1,1],[2,1]]],
  S:[[[0,1],[0,2],[1,0],[1,1]],[[0,1],[1,1],[1,2],[2,2]],[[1,1],[1,2],[2,0],[2,1]],[[0,0],[1,0],[1,1],[2,1]]],
  Z:[[[0,0],[0,1],[1,1],[1,2]],[[0,2],[1,1],[1,2],[2,1]],[[1,0],[1,1],[2,1],[2,2]],[[0,1],[1,0],[1,1],[2,0]]],
  J:[[[0,0],[1,0],[1,1],[1,2]],[[0,1],[0,2],[1,1],[2,1]],[[1,0],[1,1],[1,2],[2,2]],[[0,1],[1,1],[2,0],[2,1]]],
  L:[[[0,2],[1,0],[1,1],[1,2]],[[0,1],[1,1],[2,1],[2,2]],[[1,0],[1,1],[1,2],[2,0]],[[0,0],[0,1],[1,1],[2,1]]]
};
var KICK_JLSTZ={
  "01":[[0,0],[-1,0],[-1,-1],[0,2],[-1,2]],
  "10":[[0,0],[1,0],[1,1],[0,-2],[1,-2]],
  "12":[[0,0],[1,0],[1,1],[0,-2],[1,-2]],
  "21":[[0,0],[-1,0],[-1,-1],[0,2],[-1,2]],
  "23":[[0,0],[1,0],[1,-1],[0,2],[1,2]],
  "32":[[0,0],[-1,0],[-1,1],[0,-2],[-1,-2]],
  "30":[[0,0],[-1,0],[-1,1],[0,-2],[-1,-2]],
  "03":[[0,0],[1,0],[1,-1],[0,2],[1,2]]
};
var KICK_I={
  "01":[[0,0],[-2,0],[1,0],[-2,1],[1,-2]],
  "10":[[0,0],[2,0],[-1,0],[2,-1],[-1,2]],
  "12":[[0,0],[-1,0],[2,0],[-1,-2],[2,1]],
  "21":[[0,0],[1,0],[-2,0],[1,2],[-2,-1]],
  "23":[[0,0],[2,0],[-1,0],[2,-1],[-1,2]],
  "32":[[0,0],[-2,0],[1,0],[-2,1],[1,-2]],
  "30":[[0,0],[1,0],[-2,0],[1,2],[-2,-1]],
  "03":[[0,0],[-1,0],[2,0],[-1,-2],[2,1]]
};

var board,score,lines,level,gameOver,hold,canHold,cur,bag,gravityOn,lastDrop,paused,clearFlash;
var queue,b2b,combo,lastClear,lastWasRotate,lockTimer,lockResets,lastGarbage,msgs;
var cv=document.getElementById("game"),ctx=cv.getContext("2d");
var holdCv=document.getElementById("holdCv"),hctx=holdCv.getContext("2d");
var nextCv=document.getElementById("nextCv"),nctx=nextCv.getContext("2d");

function emptyBoard(){var b=[];for(var r=0;r<ROWS;r++){b.push(new Array(COLS).fill(0));}return b;}
function newBag(){var b=TYPES.slice();for(var i=b.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=b[i];b[i]=b[j];b[j]=t;}return b;}
function pullFromBag(){if(bag.length===0)bag=newBag();return bag.shift();}
function ensureQueue(){while(queue.length<5)queue.push(pullFromBag());}
function showMsg(text){msgs.push({text:text,until:performance.now()+1200});}
function addGarbage(n){
  for(var i=0;i<n;i++){
    var hole=Math.floor(Math.random()*COLS);
    var row=[];for(var c=0;c<COLS;c++)row.push(c===hole?0:1);
    board.shift();board.push(row);
  }
}
function cornerCount(){
  var pr=cur.row+1,pc=cur.col+1;
  var offs=[[-1,-1],[-1,1],[1,-1],[1,1]],cnt=0;
  for(var i=0;i<4;i++){
    var r=pr+offs[i][0],c=pc+offs[i][1];
    if(c<0||c>=COLS||r>=ROWS)cnt++;
    else if(r>=0&&board[r][c])cnt++;
  }
  return cnt;
}
function touchLock(){if(lockTimer!==null&&lockResets<15){lockTimer=performance.now();lockResets++;}}
function cellsOf(type,rot,row,col){return SHAPES[type][rot].map(function(c){return [row+c[0],col+c[1]];});}
function collides(cells){
  for(var i=0;i<cells.length;i++){
    var r=cells[i][0],c=cells[i][1];
    if(c<0||c>=COLS||r>=ROWS)return true;
    if(r>=0&&board[r][c]!==0)return true;
  }
  return false;
}
function spawn(type){cur={type:type,rot:0,row:0,col:3};lastWasRotate=false;lockTimer=null;lockResets=0;if(collides(cellsOf(type,0,cur.row,cur.col))){gameOver=true;}}
function lockPiece(){
  var cells=cellsOf(cur.type,cur.rot,cur.row,cur.col);
  for(var i=0;i<cells.length;i++){
    var r=cells[i][0],c=cells[i][1];
    if(r>=0&&r<ROWS)board[r][c]=1;
  }
  var isT=(cur.type==="T"&&lastWasRotate&&cornerCount()>=3);
  var clearedRows=[];
  for(var r2=ROWS-1;r2>=0;r2--){
    if(board[r2].every(function(v){return v!==0;})){clearedRows.push(r2);board.splice(r2,1);board.unshift(new Array(COLS).fill(0));r2++;}
  }
  var n=clearedRows.length;
  var names=["","single","double","triple","tetris"];
  var tspinNames=["tspin","tspin-single","tspin-double","tspin-triple"];
  lastClear=isT?tspinNames[n]:(n>0?names[n]:null);
  var difficult=(n===4)||(isT&&n>0);
  var mult=(difficult&&b2b)?1.5:1;
  if(n>0||isT){
    var base=isT?[400,800,1200,1600][n]:[0,40,100,300,1200][n];
    score+=Math.floor(base*mult*(level+1));
  }
  if(n>0){
    combo++;
    if(combo>=1)score+=50*combo*(level+1);
    lines+=n;level=Math.floor(lines/10);saveHighscore();
    clearFlash={rows:clearedRows,until:performance.now()+300};
    if(difficult){if(b2b)showMsg("BACK-TO-BACK!");b2b=true;}
    else b2b=false;
    if(isT)showMsg("T-SPIN");
    if(n===4)showMsg("TETRIS");
    if(combo>=1)showMsg("COMBO "+combo);
  }else{
    combo=-1;
    if(isT)showMsg("T-SPIN");
  }
  canHold=true;
  lockTimer=null;lockResets=0;
  if(gameOver)return;
  spawn(queue.shift());
  ensureQueue();
  if(collides(cellsOf(cur.type,0,cur.row,cur.col)))gameOver=true;
}
function tryMove(dr,dc){
  var cells=cellsOf(cur.type,cur.rot,cur.row+dr,cur.col+dc);
  if(!collides(cells)){cur.row+=dr;cur.col+=dc;lastWasRotate=false;touchLock();return true;}
  return false;
}
function tryRotate(dir){
  if(cur.type==="O")return;
  var from=cur.rot,to=(cur.rot+dir+4)%4;
  var table=(cur.type==="I")?KICK_I:KICK_JLSTZ;
  var kicks=table[""+from+to];
  for(var i=0;i<kicks.length;i++){
    var dc=kicks[i][0],dr=-kicks[i][1];
    var cells=cellsOf(cur.type,to,cur.row+dr,cur.col+dc);
    if(!collides(cells)){cur.rot=to;cur.row+=dr;cur.col+=dc;lastWasRotate=true;touchLock();return;}
  }
}
function ghostCells(){
  var g={row:cur.row,col:cur.col};
  while(!collides(cellsOf(cur.type,cur.rot,g.row+1,g.col)))g.row++;
  return cellsOf(cur.type,cur.rot,g.row,g.col);
}
function hardDrop(){while(tryMove(1,0));lockPiece();}
function doHold(){
  if(!canHold)return;
  canHold=false;
  var old=cur.type;
  if(hold===null){hold=old;spawn(queue.shift());ensureQueue();}
  else{var t=hold;hold=old;spawn(t);}
  if(collides(cellsOf(cur.type,0,cur.row,cur.col)))gameOver=true;
}
function speedMs(){return Math.max(80,800-level*70);}

function reset(withGravity){
  board=emptyBoard();score=0;lines=0;level=0;gameOver=false;hold=null;canHold=true;paused=false;clearFlash=null;
  b2b=false;combo=-1;lastClear=null;lastWasRotate=false;lockTimer=null;lockResets=0;msgs=[];lastGarbage=performance.now();
  bag=newBag();queue=[];ensureQueue();spawn(queue.shift());ensureQueue();
  gravityOn=!!withGravity;lastDrop=performance.now();
}
function getHighscore(){var v=parseInt(localStorage.getItem("highscore"),10);return isNaN(v)?0:v;}
function saveHighscore(){if(score>getHighscore())localStorage.setItem("highscore",String(score));}

function drawCell(c,r,col,ghost){
  var x=c*CELL,y=r*CELL;
  if(ghost){
    c.strokeStyle=PAL.mid;c.lineWidth=2;c.strokeRect(x+3,y+3,CELL-6,CELL-6);
    return;
  }
  c.fillStyle=PAL.dark;c.fillRect(x,y,CELL,CELL);
  c.fillStyle=PAL.mid;c.fillRect(x+3,y+3,CELL-6,CELL-6);
  c.fillStyle=PAL.light;c.fillRect(x+3,y+3,CELL-10,4);
}
function drawMini(c,type){
  c.clearRect(0,0,c.canvas.width,c.canvas.height);
  if(!type)return;
  var cells=SHAPES[type][0];
  var minR=9,maxR=-1,minC=9,maxC=-1;
  cells.forEach(function(p){minR=Math.min(minR,p[0]);maxR=Math.max(maxR,p[0]);minC=Math.min(minC,p[1]);maxC=Math.max(maxC,p[1]);});
  var w=(maxC-minC+1),h=(maxR-minR+1);
  var s=16,ox=(c.canvas.width-w*s)/2-minC*s,oy=(c.canvas.height-h*s)/2-minR*s;
  cells.forEach(function(p){
    var x=ox+p[1]*s,y=oy+p[0]*s;
    c.fillStyle=PAL.dark;c.fillRect(x,y,s,s);
    c.fillStyle=PAL.mid;c.fillRect(x+2,y+2,s-4,s-4);
  });
}
function drawQueue(c,types){
  c.clearRect(0,0,c.canvas.width,c.canvas.height);
  var band=c.canvas.height/5;
  for(var i=0;i<5;i++){
    var t=types[i];if(!t)continue;
    var cells=SHAPES[t][0];
    var minR=9,maxR=-1,minC=9,maxC=-1;
    cells.forEach(function(p){minR=Math.min(minR,p[0]);maxR=Math.max(maxR,p[0]);minC=Math.min(minC,p[1]);maxC=Math.max(maxC,p[1]);});
    var s=11,w=(maxC-minC+1)*s,h=(maxR-minR+1)*s;
    var ox=(c.canvas.width-w)/2-minC*s,oy=i*band+(band-h)/2-minR*s;
    cells.forEach(function(p){
      var x=ox+p[1]*s,y=oy+p[0]*s;
      c.fillStyle=PAL.dark;c.fillRect(x,y,s,s);
      c.fillStyle=PAL.mid;c.fillRect(x+1,y+1,s-2,s-2);
    });
  }
}
function render(){
  ctx.fillStyle=PAL.bg;ctx.fillRect(0,0,cv.width,cv.height);
  ctx.strokeStyle=PAL.light;ctx.lineWidth=1;
  for(var r=0;r<=ROWS;r++){ctx.beginPath();ctx.moveTo(0,r*CELL+0.5);ctx.lineTo(cv.width,r*CELL+0.5);ctx.stroke();}
  for(var c2=0;c2<=COLS;c2++){ctx.beginPath();ctx.moveTo(c2*CELL+0.5,0);ctx.lineTo(cv.width,c2*CELL+0.5);ctx.stroke();}
  for(var r2=0;r2<ROWS;r2++)for(var c3=0;c3<COLS;c3++)if(board[r2][c3])drawCell(ctx,c3,r2,false,false);
  if(!gameOver&&cur){
    var g=ghostCells();
    g.forEach(function(p){if(p[0]>=0)drawCell(ctx,p[1],p[0],true);});
    cellsOf(cur.type,cur.rot,cur.row,cur.col).forEach(function(p){if(p[0]>=0)drawCell(ctx,p[1],p[0],false);});
  }
  var now=performance.now();
  if(clearFlash&&now<clearFlash.until){
    ctx.fillStyle=(Math.floor(now/80)%2===0)?PAL.bg:PAL.light;
    for(var i=0;i<clearFlash.rows.length;i++){
      var rr=clearFlash.rows[i];
      ctx.fillRect(0,rr*CELL,cv.width,CELL);
    }
  }else if(clearFlash){clearFlash=null;}
  if(msgs.length){
    ctx.font="bold 16px 'Courier New',monospace";ctx.textAlign="center";
    for(var mi=0;mi<msgs.length;mi++){
      var my=cv.height/3+mi*24;
      ctx.fillStyle=PAL.dark;ctx.globalAlpha=0.75;ctx.fillRect(cv.width/2-75,my-15,150,21);ctx.globalAlpha=1;
      ctx.fillStyle=PAL.bg;ctx.fillText(msgs[mi].text,cv.width/2,my+2);
    }
  }
  if(paused){
    ctx.fillStyle=PAL.dark;ctx.globalAlpha=0.6;
    ctx.fillRect(0,cv.height/2-30,cv.width,60);
    ctx.globalAlpha=1;
    ctx.fillStyle=PAL.bg;ctx.font="bold 28px 'Courier New',monospace";ctx.textAlign="center";
    ctx.fillText("PAUSE",cv.width/2,cv.height/2+10);
  }
  var nowM=performance.now();
  msgs=msgs.filter(function(m){return m.until>nowM;});
  document.getElementById("score").textContent=score;
  document.getElementById("highscore").textContent=getHighscore();
  document.getElementById("level").textContent=level;
  document.getElementById("lines").textContent=lines;
  drawMini(hctx,hold);
  drawQueue(nctx,queue);
}
function loop(now){
  if(gravityOn&&!gameOver&&!paused&&cur){
    if(now-lastDrop>speedMs()){
      lastDrop=now;
      tryMove(1,0);
    }
    if(collides(cellsOf(cur.type,cur.rot,cur.row+1,cur.col))){
      if(lockTimer===null)lockTimer=now;
      else if(now-lockTimer>=500)lockPiece();
    }else{lockTimer=null;}
    if(level>=3){
      if(lastGarbage===null)lastGarbage=now;
      else if(now-lastGarbage>=20000){lastGarbage=now;addGarbage(1);}
    }else{lastGarbage=null;}
  }else{lastDrop=now;}
  render();
  requestAnimationFrame(loop);
}

document.addEventListener("keydown",function(e){
  var k=e.code;
  if(["ArrowLeft","ArrowRight","ArrowDown","ArrowUp","Space"].indexOf(k)>=0)e.preventDefault();
  if(k==="Enter"){reset(true);return;}
  if(k==="KeyP"&&!gameOver){paused=!paused;return;}
  if(paused||gameOver||!cur)return;
  if(k==="ArrowLeft")tryMove(0,-1);
  else if(k==="ArrowRight")tryMove(0,1);
  else if(k==="ArrowDown")tryMove(1,0);
  else if(k==="ArrowUp"||k==="KeyX")tryRotate(1);
  else if(k==="KeyZ")tryRotate(-1);
  else if(k==="Space")hardDrop();
  else if(k==="KeyC")doHold();
});

Object.defineProperty(window,"game",{get:function(){
  return {
    board:board.map(function(row){return row.slice();}),
    score:score,lines:lines,level:level,gameOver:gameOver,paused:paused,
    hold:hold,next:queue[0]||null,queue:queue.slice(),b2b:b2b,combo:combo,lastClear:lastClear
  };
}});
window.gameTest={
  reset:function(){reset(false);},
  setBoard:function(b){board=b.map(function(row){return row.slice();});},
  spawn:function(t){cur={type:t,rot:0,row:0,col:3};lastWasRotate=false;lockTimer=null;lockResets=0;},
  addGarbage:function(n){addGarbage(n);},
  current:function(){
    if(!cur)return null;
    return {type:cur.type,cells:cellsOf(cur.type,cur.rot,cur.row,cur.col)};
  },
  ghost:function(){return {cells:ghostCells()};}
};

reset(true);
requestAnimationFrame(loop);
})();
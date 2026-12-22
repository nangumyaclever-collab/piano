from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return '''
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Real Piano</title>
<style>
body{margin:0;background:radial-gradient(#444,#000);overflow:hidden;font-family:sans-serif}
#wrap{position:absolute;top:50%;left:50%;width:96vw;height:70vh;transform:translate(-50%,-50%) perspective(900px) rotateX(18deg)}
@media (orientation:portrait){
 #wrap{width:96vh;height:70vw;transform:translate(-50%,-50%) rotate(90deg) perspective(900px) rotateX(18deg)}
}
h1{color:#FFCC00;text-align:center;margin:5px;text-shadow:2px 2px 5px black}
#piano{position:relative;height:85%;background:linear-gradient(#3a1c00,#120800);padding:18px 10px 10px;border-radius:12px;box-shadow:0 30px 50px black}
.white{position:absolute;top:28px;bottom:10px;background:linear-gradient(white,#ddd);border:1px solid #999;border-radius:0 0 6px 6px;box-shadow:inset -3px 0 5px #bbb,0 6px 4px #0008;cursor:pointer}
.white:active,.white.on{background:linear-gradient(#ffe680,#FFCC00);transform:translateY(3px)}
.black{position:absolute;top:28px;height:58%;background:linear-gradient(#555,#000);border-radius:0 0 5px 5px;z-index:2;box-shadow:0 8px 6px black;cursor:pointer}
.black:active,.black.on{background:linear-gradient(#FFCC00,#aa8800);transform:translateY(3px)}
span{position:absolute;bottom:8px;left:0;right:0;text-align:center;color:#888;font-size:12px}
</style></head>
<body><div id="wrap"><h1>🎹 Real Piano</h1><div id="piano"></div></div>
<script>
let ctx=new (window.AudioContext||window.webkitAudioContext)();
let whites=[0,2,4,5,7,9,11,12,14,16,17,19,21,23,24];
let names=['C','D','E','F','G','A','B','C','D','E','F','G','A','B','C'];
let blacks={0:1,1:3,3:6,4:8,5:10,7:13,8:15,10:18,11:20,12:22};
let piano=document.getElementById('piano'),W=100/whites.length;
function play(semi,el){
 ctx.resume();
 let f=261.63*Math.pow(2,semi/12);
 let o=ctx.createOscillator(),o2=ctx.createOscillator(),g=ctx.createGain();
 o.type='triangle';o.frequency.value=f;
 o2.type='sine';o2.frequency.value=f*2;
 let g2=ctx.createGain();g2.gain.value=.25;
 o.connect(g);o2.connect(g2);g2.connect(g);g.connect(ctx.destination);
 g.gain.setValueAtTime(.6,ctx.currentTime);
 g.gain.exponentialRampToValueAtTime(.001,ctx.currentTime+2.5);
 o.start();o2.start();o.stop(ctx.currentTime+2.5);o2.stop(ctx.currentTime+2.5);
 el.classList.add('on');setTimeout(()=>el.classList.remove('on'),250);
}
whites.forEach((s,i)=>{
 let k=document.createElement('div');k.className='white';
 k.style.left=(i*W)+'%';k.style.width=W+'%';
 k.innerHTML='<span>'+names[i]+'</span>';
 k.onpointerdown=e=>{e.preventDefault();play(s,k)};
 piano.appendChild(k);
 if(blacks[i]!==undefined){
  let b=document.createElement('div');b.className='black';
  b.style.left=((i+1)*W-W*.32)+'%';b.style.width=(W*.64)+'%';
  b.onpointerdown=e=>{e.preventDefault();e.stopPropagation();play(blacks[i],b)};
  piano.appendChild(b);
 }
});
</script></body></html>
'''
if __name__=='__main__':
    app.run()

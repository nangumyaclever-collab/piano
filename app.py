from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return '''
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Piano</title></head>
<body style="background:#222;text-align:center;font-family:sans-serif">
<h1 style="color:white">🎹 Piano</h1>
<div id="keys"></div>
<script>
let notes=[261,293,329,349,392,440,493,523];
let names=['C','D','E','F','G','A','B','C'];
let ctx=new (window.AudioContext||window.webkitAudioContext)();
notes.forEach((f,i)=>{
 let b=document.createElement('button');
 b.textContent=names[i];
 b.style.cssText='width:11%;height:220px;background:white;border:1px solid black;border-radius:0 0 8px 8px;font-size:18px;vertical-align:top';
 b.onclick=()=>{
  let o=ctx.createOscillator(),g=ctx.createGain();
  o.frequency.value=f;o.connect(g);g.connect(ctx.destination);
  g.gain.setValueAtTime(0.5,ctx.currentTime);
  g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+1);
  o.start();o.stop(ctx.currentTime+1);
  b.style.background='#FFCC00';setTimeout(()=>b.style.background='white',200);
 };
 document.getElementById('keys').appendChild(b);
});
</script></body></html>
'''
if __name__=='__main__':
    app.run()

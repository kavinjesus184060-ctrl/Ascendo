import * as T from 'three';
import {WebGLPathTracer,GradientEquirectTexture} from 'three-gpu-pathtracer';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const q=new URLSearchParams(location.search),room=q.get('room')||'study',PX=+(q.get('w')||900),N=+(q.get('n')||60);
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const W=1.8,H=1.5,YC=.45,D=2.6;
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(PX,Math.round(PX*H/W));
r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.3;document.body.append(r.domElement);r.domElement.style.width='590px';r.domElement.style.height='auto';
const s=new T.Scene(),cam=new T.PerspectiveCamera(2*Math.atan(H/2/D)*180/Math.PI,W/H,.05,20);cam.position.set(0,YC,D);cam.updateMatrixWorld();
const M=(c,ro=.7,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:ro,...o});
const add=(g,m,x=0,y=0,z=0,ry=0,rx=0,rz=0)=>{const e=new T.Mesh(g,m);e.position.set(x,y,z);e.rotation.set(rx,ry,rz);s.add(e);return e};
const box=(w,h,d,m,x,y,z,ry=0,rad=.002)=>add(new RoundedBoxGeometry(w,h,d,3,Math.min(rad,w/2.1,h/2.1,d/2.1)),m,x,y,z,ry);
const cyl=(a,b,h,m,x,y,z,rx=0,rz=0)=>add(new T.CylinderGeometry(a,b,h,48),m,x,y,z,0,rx,rz);
const lathe=(p,m,x,y,z)=>add(new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),64),m,x,y,z);
const tube=(pts,rad,m)=>add(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),40,rad,12),m);
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return t};
const wood=(base,dark)=>tex(2048,512,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<520;i++){const y=rnd()*h,a=rnd()*.13;g.strokeStyle=dark;g.globalAlpha=a;g.lineWidth=.5+rnd()*2.5;g.beginPath();g.moveTo(0,y);const k=rnd()*14-7;for(let x=0;x<=w;x+=128)g.lineTo(x,y+Math.sin(x/420+k)*5);g.stroke()}});
const plaster=c=>tex(1024,1024,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.globalAlpha=.0055;g.fillStyle=rnd()>.5?'#fff':'#000';const x=rnd()*w,y=rnd()*h,k=20+rnd()*110;g.beginPath();g.ellipse(x,y,k,k*(.3+rnd()*.5),rnd()*3,0,7);g.fill()}});
const C={study:{wall:'#d9cfc0',base:'#b98a5a',dark:'#6b4424',lamp:'#c79a4a',pot:'#e9e2d6'},money:{wall:'#a88c70',base:'#5a3a25',dark:'#24140a',lamp:'#c9983c',pot:'#1d1b19'},trading:{wall:'#b9bdc0',base:'#2b2b2d',dark:'#111',lamp:'#1a1a1a',pot:'#f0efec'}}[room];
const wm=M('#fff',.95);wm.map=plaster(C.wall);wm.map.repeat.set(3,3);add(new T.PlaneGeometry(7,5),wm,0,.8,0);
const dm=M('#fff',.42,{clearcoat:.15,clearcoatRoughness:.4});dm.map=wood(C.base,C.dark);
box(3.4,.035,.62,dm,0,-.0175,.31,0,.004);
box(3.3,.16,.5,dm,0,-.13,.27,0,.004);
const brass=M(C.lamp,.28,{metalness:room==='trading'?.3:1}),white=M('#ece6da',.35),black=M('#161514',.45);
function books(x,z,cols,ry0=0){let y=0;cols.forEach(([c,h,w,d])=>{const ry=ry0+(rnd()-.5)*.16;box(w,h,d,M(c,.65),x,y+h/2,z,ry,.0025);const pg=box(w-.006,h-.007,d-.004,M('#efe6d3',.9),x+.004*Math.cos(ry),y+h/2,z,ry,.001);pg.scale.x=1.0;y+=h});return y}
function mug(x,z,m,y=0){lathe([[0,0],[.034,0],[.038,.006],[.039,.09],[.0365,.092],[.035,.088],[.034,.012],[0,.012]],m,x,y,z);add(new T.TorusGeometry(.024,.0055,16,40,Math.PI*1.15),m,x+.038,y+.048,z,0,0,-Math.PI*.57);cyl(.0345,.0345,.002,M('#2b1509',.15),x,y+.076,z)}
function leafPlant(x,z,h,n,m){lathe([[0,0],[.045,0],[.058,.09],[.06,.1],[.054,.1],[.05,.08],[0,.08]],m,x,0,z);const g=[M('#3f6b3a',.5),M('#2f5a33',.5),M('#5b8447',.5)];
 for(let i=0;i<n;i++){const a=i/n*6.28*2.4+rnd()*.5,l=h*(.55+rnd()*.5),sp=.05+rnd()*.10,ex=x+Math.cos(a)*sp,ez=z+Math.sin(a)*sp*.7,ty=.09+l;tube([[x,.08,z],[x+Math.cos(a)*sp*.35,.08+l*.6,z+Math.sin(a)*sp*.3],[ex,ty,ez]],.0014,g[1]);
  const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(.032,.02,.03,.06,0,.092);sh.bezierCurveTo(-.03,.06,-.032,.02,0,0);const G=new T.ShapeGeometry(sh,16),p=G.attributes.position;for(let k=0;k<p.count;k++)p.setZ(k,-Math.pow(p.getY(k),2)*4+Math.abs(p.getX(k))*.35);G.computeVertexNormals();const mm=g[i%3];mm.side=T.DoubleSide;const L=new T.Mesh(G,mm);L.position.set(ex,ty-.01,ez);L.rotation.order='YXZ';L.rotation.set(.5+rnd()*.7,-a+Math.PI/2,0);L.scale.setScalar(.75+rnd()*.5);s.add(L)}}
function stems(x,z){lathe([[0,0],[.04,0],[.062,.05],[.058,.10],[.026,.16],[.022,.19],[.027,.2],[.02,.198],[.018,.16],[0,.02]],M('#1d1b19',.3),x,0,z);const m=M('#c9a873',.9);for(let i=0;i<11;i++){const a=rnd()*6.28,k=.04+rnd()*.10,h=.36+rnd()*.13,ex=x+Math.cos(a)*k,ez=z+Math.sin(a)*k*.5;tube([[x,.16,z],[x+Math.cos(a)*k*.3,h*.7,z],[ex,h,ez]],.0011,m);const e=add(new T.SphereGeometry(.0085,16,24),m,ex,h+.02,ez,0,0,-Math.cos(a)*.3);e.scale.y=4}}
function lamp(x,z,on){cyl(.075,.078,.014,brass,x,.007,z);tube([[x,.01,z],[x,.2,z],[x,.40,z],[x-.03,.475,z],[x-.09,.49,z+.02]],.0055,brass);const G=new T.CylinderGeometry(.028,.075,.085,64,1,true);const b=brass.clone();b.side=T.DoubleSide;add(G,b,x-.105,.445,z+.02,0,0,-.22);add(new T.SphereGeometry(.023,32,24),new T.MeshStandardMaterial({color:'#fff',emissive:'#ffcf8f',emissiveIntensity:on}),x-.112,.425,z+.02)}
function laptop(x,z,ry){const g=new T.Group(),al=M('#8d9094',.35,{metalness:.8});const b=(w,h,d,m,X,Y,Z,rx=0)=>{const e=new T.Mesh(new RoundedBoxGeometry(w,h,d,3,.003),m);e.position.set(X,Y,Z);e.rotation.x=rx;g.add(e);return e};b(.33,.014,.225,al,0,.007,0);b(.285,.002,.1,black,0,.0145,-.035);
 const L=new T.Group();L.position.set(0,.014,-.112);L.rotation.x=-.24;const e=new T.Mesh(new RoundedBoxGeometry(.33,.215,.007,3,.003),black);e.position.y=.1075;L.add(e);
 const t=tex(1200,760,(c,w,h)=>{c.fillStyle='#0c1117';c.fillRect(0,0,w,h);c.strokeStyle='#1d2630';for(let i=1;i<8;i++){c.beginPath();c.moveTo(0,i*h/8);c.lineTo(w,i*h/8);c.stroke()}let v=520;for(let i=0;i<44;i++){const o=v;v+=(rnd()-.58)*62;v=Math.max(120,Math.min(660,v));const up=v<o;c.fillStyle=c.strokeStyle=up?'#25a97a':'#d2524c';const X=30+i*26;c.fillRect(X,Math.min(o,v),16,Math.max(5,Math.abs(o-v)));c.fillRect(X+7,Math.min(o,v)-rnd()*34,2,Math.abs(o-v)+20+rnd()*45)}});
 const sc=new T.Mesh(new T.PlaneGeometry(.316,.2),new T.MeshStandardMaterial({color:'#000',emissive:'#fff',emissiveMap:t,emissiveIntensity:1.1,roughness:.3}));sc.position.set(0,.108,.0042);L.add(sc);g.add(L);g.position.set(x,0,z);g.rotation.y=ry;s.add(g)}
if(room==='study'){
 books(-.2,.24,[['#26364a',.032,.21,.15],['#c9a24b',.024,.2,.145],['#8c3b2b',.028,.185,.135]],.08);mug(.2,.3,white);
 leafPlant(-.70,.2,.26,16,white);lamp(.72,.2,6);
 box(.14,.012,.2,M('#1f1d1b',.6),.03,.006,.42,-.25);cyl(.0035,.0035,.14,brass,.03,.0155,.42,Math.PI/2,.7);
 books(-.44,.26,[['#e2d8c4',.02,.2,.15],['#40533f',.03,.19,.14]],-.12);
}else if(room==='money'){
 books(-.17,.25,[['#151413',.034,.23,.16],['#7a5a2c',.022,.21,.15]],.05);
 const cn=M('#d8a63e',.25,{metalness:1});let y=.056;for(let i=0;i<9;i++){cyl(.0145,.0145,.0032,cn,-.17+(rnd()-.5)*.003,y+i*.0034+.0016,.25)}for(let i=0;i<5;i++)cyl(.0145,.0145,.0032,cn,-.13+(rnd()-.5)*.003,y+i*.0034+.0016,.265);
 mug(.19,.3,M('#191817',.3));stems(-.68,.2);lamp(.72,.2,14);
 box(.15,.014,.21,M('#4a2716',.5),.45,.007,.33,.2);cyl(.0038,.0038,.14,brass,.45,.018,.33,Math.PI/2,-.5);
}else{
 laptop(-.02,.33,.0);mug(.27,.3,M('#202225',.4));leafPlant(.68,.2,.24,15,white);
 books(-.36,.24,[['#22262b',.03,.21,.15],['#a9adb0',.022,.2,.145],['#2f5d50',.024,.19,.14]],.1);lamp(-.60,.2,8);
}
const L=new T.RectAreaLight('#fff1dc',room==='money'?9:10,1.3,1.3);L.position.set(-1.9,1.9,1.7);L.lookAt(.1,.35,0);s.add(L);
const L2=new T.RectAreaLight('#dfe9ff',1.6,2,1.4);L2.position.set(1.9,1.0,2.4);L2.lookAt(0,.3,0);s.add(L2);
const env=new GradientEquirectTexture();env.topColor.set('#fff4e6');env.bottomColor.set('#7d6f60');env.update();s.environment=env;s.environmentIntensity=room==='money'?.42:.5;
const p=new WebGLPathTracer(r);p.bounces=5;p.filterGlossyFactor=.5;p.tiles.set(2,2);p.renderToCanvas=true;p.setScene(s,cam);
const ch=new MessageChannel();ch.port1.onmessage=()=>go();window.st=()=>p.samples;const go=()=>{p.renderSample();if(p.samples<N){const g=r.getContext();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(4));ch.port2.postMessage(0)}else r.domElement.toBlob(b=>fetch('/save/'+room+(q.get('tag')||''),{method:'POST',body:b}).then(()=>{const o=['study','money','trading'],k=o.indexOf(room)+1;if(q.get('all')&&o[k]){q.set('room',o[k]);location.search=q}else document.title='DONE'}))};go();

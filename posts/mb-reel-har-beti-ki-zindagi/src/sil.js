// Realistic silhouette figures. Feet at (0,0), facing right (+x), y up is negative.
const PLUM='#6D1B4F', ROSE='#B8577F', GOLD='#F2A33A', GOLDD='#D98A1F', INKP='#4A0F35';
const f1=n=>n.toFixed(1);
// Catmull-Rom closed / open path through points
function cr(pts,closed=true,ten=0.5){
  const n=pts.length; let d=`M${f1(pts[0][0])} ${f1(pts[0][1])}`;
  const P=i=>closed?pts[(i+n)%n]:pts[Math.max(0,Math.min(n-1,i))];
  const last=closed?n:n-1;
  for(let i=0;i<last;i++){const p0=P(i-1),p1=P(i),p2=P(i+1),p3=P(i+2);
    const c1=[p1[0]+(p2[0]-p0[0])*ten/3,p1[1]+(p2[1]-p0[1])*ten/3], c2=[p2[0]-(p3[0]-p1[0])*ten/3,p2[1]-(p3[1]-p1[1])*ten/3];
    d+=` C${f1(c1[0])} ${f1(c1[1])} ${f1(c2[0])} ${f1(c2[1])} ${f1(p2[0])} ${f1(p2[1])}`;}
  return d+(closed?'Z':'');
}
const shape=(pts,c)=>`<path d="${cr(pts)}" fill="${c}"/>`;
const stroke=(pts,w,c)=>`<path d="${cr(pts,false)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const circ=(p,r,c)=>`<circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(r)}" fill="${c}"/>`;
function cap(a,b,ra,rb,c){ const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;
  return `<polygon points="${f1(a[0]+nx*ra)},${f1(a[1]+ny*ra)} ${f1(b[0]+nx*rb)},${f1(b[1]+ny*rb)} ${f1(b[0]-nx*rb)},${f1(b[1]-ny*rb)} ${f1(a[0]-nx*ra)},${f1(a[1]-ny*ra)}" fill="${c}"/>`+circ(a,ra,c)+circ(b,rb,c); }
const add=(p,v)=>[p[0]+v[0],p[1]+v[1]];
const pol=(o,len,deg)=>[o[0]+len*Math.sin(deg*Math.PI/180), o[1]+len*Math.cos(deg*Math.PI/180)]; // deg 0 = straight down, + = forward
// head profile facing right; u = head height
function head(c,u,col,tilt=0){
  const P=[[0,-0.52],[0.3,-0.42],[0.4,-0.2],[0.42,-0.08],[0.53,0.05],[0.44,0.12],[0.46,0.19],[0.42,0.24],[0.44,0.3],[0.36,0.42],[0.18,0.5],[-0.02,0.44],[-0.36,0.26],[-0.44,-0.05],[-0.34,-0.38]];
  const a=tilt*Math.PI/180, cs=Math.cos(a), sn=Math.sin(a);
  return shape(P.map(([x,y])=>[c[0]+(x*cs-y*sn)*u, c[1]+(x*sn+y*cs)*u]),col);
}
// generic person. o: options
function person(o){
  const u=o.u, col=o.col, s=[];
  const H=o.hip, S=o.sh, N=add(S,[0.06*u,-0.32*u]), HC=add(N,[0.06*u+(o.headDx||0)*u,-0.5*u]);
  // back leg first (darker), then back arm
  const leg=(K,A,toe,c)=>{ const lw=o.legW||1; s.push(cap(H,K,0.27*u*lw,0.15*u*lw,c)); s.push(cap(K,A,0.15*u*lw,0.075*u,c)); s.push(cap(add(A,[0.02*u,0]),toe,0.08*u,0.05*u,c)); };
  const arm=(E,W,c)=>{ s.push(cap(S,E,0.16*u,0.12*u,c)); s.push(cap(E,W,0.12*u,0.075*u,c)); s.push(circ(W,0.1*u,c)); };
  const back=o.backCol||col;
  if(o.hairLong) s.push(stroke(o.hairLong,0.22*u,col));
  leg(o.k2,o.a2,o.t2,back); if(o.e2) arm(o.e2,o.w2,back);
  // torso (side view)
  const fem=!o.male, bw=o.male?0.5:0.4;
  const T=[add(N,[-0.14*u,0.02*u]), add(S,[-bw*u,0.15*u]), add(S,[-(bw-0.05)*u,0.8*u]), add(H,[-0.32*u,-0.75*u]), add(H,[-0.48*u,-0.05*u]), add(H,[-0.2*u,0.22*u]), add(H,[0.32*u,0.1*u]), add(H,[0.28*u,-0.8*u]),
     add(S,[(fem?0.5:0.38)*u,(fem?0.6:0.45)*u]), add(S,[0.34*u,0.12*u]), add(N,[0.14*u,0.1*u])];
  s.push(shape(T,col));
  if(o.belly) s.push(circ(add(H,[0.42*u,-0.8*u]),0.58*u,col));
  // neck + head
  s.push(cap(N,add(HC,[0,0.3*u]),0.15*u,0.13*u,col)); s.push(head(HC,u,col,o.tilt||0));
  // garment: kurta / frock flaring to hem
  if(o.hem){ const hb=o.hem, fl=o.flare||0, a=add(H,[-0.4*u,-0.7*u]), b=add(H,[0.3*u+(o.belly?0.35*u:0),-0.7*u]), c2=[hb[1]+fl,hb[2]], d=[hb[0]-fl*0.6,hb[2]];
    s.push(`<path d="M${f1(a[0])} ${f1(a[1])} L${f1(b[0])} ${f1(b[1])} Q${f1(b[0]+0.05*u)} ${f1((b[1]+c2[1])/2)} ${f1(c2[0])} ${f1(c2[1])} Q${f1((c2[0]+d[0])/2)} ${f1(c2[1]+0.08*u)} ${f1(d[0])} ${f1(d[1])} Q${f1(a[0]-0.1*u)} ${f1((a[1]+d[1])/2)} ${f1(a[0])} ${f1(a[1])}Z" fill="${col}"/>`); }
  // front leg + front arm
  leg(o.k1,o.a1,o.t1,col);
  if(o.e1) arm(o.e1,o.w1,col);
  // hair
  if(o.bun) s.push(circ(add(HC,[-0.42*u,-0.05*u]),0.24*u,col));
  if(o.pony) s.push(stroke(o.pony,0.16*u,col));
  if(o.male) s.push(shape([add(HC,[-0.44*u,0.05*u]),add(HC,[-0.36*u,-0.42*u]),add(HC,[0.05*u,-0.6*u]),add(HC,[0.34*u,-0.42*u]),add(HC,[0.1*u,-0.3*u])],col));
  // dupatta
  if(o.dup) s.push(stroke(o.dup,0.2*u,GOLD));
  return s.join('');
}
// walk cycle helper
function walkLegs(H,u,ph,stride=0.5,legLen=3.6){
  const th=u*legLen*0.5, sh=u*legLen*0.5;
  const legAt=(p)=>{ const sw=Math.sin(p)*stride*45; const knee=Math.max(0,Math.sin(p+1.3))*30;
    const K=pol(H,th,sw); const A=pol(K,sh,sw-knee); const lift=Math.max(0,-Math.cos(p))*0; return [K,A,add(A,[0.32*u,0.02*u])]; };
  return [legAt(ph),legAt(ph+Math.PI)];
}
function ground(L){ // put lowest ankle on y=0
  return L;
}
// ---------- stages ----------
function baby(t){ // crawling, side view
  const u=70, c=ROSE, ph=t*2*Math.PI*0.9, s=[];
  const hip=[-60,-150], sh=[60,-150];
  const kb=add(hip,[-10+Math.sin(ph)*14,95]), kf=add(hip,[10-Math.sin(ph)*14,95]);
  s.push(cap(hip,kb,30,20,INKP===c?c:'#9E4570')); s.push(cap(kb,add(kb,[-75,0]),20,14,'#9E4570'));
  s.push(cap(sh,add(sh,[-8+Math.sin(ph+Math.PI)*16,140]),20,14,'#9E4570'));
  s.push(shape([add(hip,[-45,-10]),add(hip,[0,-48]),add(sh,[10,-46]),add(sh,[40,-10]),add(sh,[20,30]),add(hip,[-10,36])],c));
  s.push(circ(add(hip,[-30,0]),46,c));
  s.push(cap(hip,kf,30,20,c)); s.push(cap(kf,add(kf,[-75,0]),20,14,c));
  s.push(cap(sh,add(sh,[8+Math.sin(ph)*16,140]),20,14,c));
  s.push(head([132,-210],100,c,8)); s.push(circ([112,-262],16,c));
  return s.join('');
}
function papaToddler(t){
  const s=[]; const ph=t*2*Math.PI*0.8;
  // papa: u=92, height ~ 7.5u
  const u=92, H=[0,-3.75*u], [[K1,A1,T1],[K2,A2,T2]]=walkLegs(H,u,ph,0.35,3.7);
  const S=add(H,[0.12*u,-2.6*u]);
  s.push(person({u,col:'#4E2A44',backCol:'#3A1F33',male:true,hip:H,sh:S,k1:K1,a1:A1,t1:T1,k2:K2,a2:A2,t2:T2,
    e1:add(S,[0.25*u,1.25*u]), w1:[150,-2.05*u], e2:add(S,[-0.25*u,1.2*u]),w2:add(S,[-0.15*u+Math.sin(ph)*20,2.3*u]),
    hem:[H[0]-0.45*u,H[0]+0.45*u,H[1]+1.35*u], legW:1.05}));
  // toddler: u=78, height ~3.8u, hand up to papa
  const v=74, h2=[205,-1.55*v], st=Math.sin(ph)*0.5;
  const [[k1,a1,t1],[k2,a2,t2]]=walkLegs(h2,v,ph+0.4,0.45,1.55);
  const s2=add(h2,[0.05*v,-1.15*v]);
  s.push(person({u:v,col:PLUM,backCol:INKP,hip:h2,sh:s2,k1,a1,t1,k2,a2,t2,e1:add(s2,[-0.25*v,-0.55*v]),w1:[160,-2.05*u],
    e2:add(s2,[0.15*v,0.6*v]),w2:add(s2,[0.32*v,1.1*v]),hem:[h2[0]-0.6*v,h2[0]+0.62*v,h2[1]+0.55*v],flare:0.1*v,bun:true,headDx:0.05}));
  return s.join('');
}
function girl(t){ // running, ponytail, school bag
  const u=84, ph=t*2*Math.PI*1.3, bob=-Math.abs(Math.sin(ph))*14;
  const H=[0,-2.9*u+bob], S=add(H,[0.25*u,-2.1*u]);
  const [[K1,A1,T1],[K2,A2,T2]]=walkLegs(H,u,ph,0.95,2.9);
  const sw=Math.sin(ph)*55;
  const HC=add(S,[0.36*u,-0.82*u]);
  const s=[];
  s.push(`<rect x="${f1(S[0]-0.75*u)}" y="${f1(S[1]+0.05*u)}" width="${f1(0.5*u)}" height="${f1(1.05*u)}" rx="${f1(0.12*u)}" fill="${GOLD}"/>`);
  s.push(person({u,col:ROSE,backCol:'#9E4570',hip:H,sh:S,k1:K1,a1:A1,t1:T1,k2:K2,a2:A2,t2:T2,
    e1:pol(S,0.8*u,-sw-10),w1:pol(pol(S,0.8*u,-sw-10),0.75*u,-sw+60), e2:pol(S,0.8*u,sw-10),w2:pol(pol(S,0.8*u,sw-10),0.75*u,sw+60),
    hem:[H[0]-0.55*u,H[0]+0.6*u,H[1]+0.95*u],flare:0.25*u,tilt:6,
    pony:[add(HC,[-0.38*u,-0.25*u]),add(HC,[-0.85*u,-0.05*u+Math.sin(ph)*10]),add(HC,[-1.05*u,0.35*u])]}));
  return s.join('');
}
function woman(t){ // walking tall, reaching up to a star; open long hair
  const u=86, ph=t*2*Math.PI*0.55, H=[0,-3.7*u], S=add(H,[0.12*u,-2.55*u]);
  const [[K1,A1,T1],[K2,A2,T2]]=walkLegs(H,u,ph,0.32,3.7); const r=Math.sin(t*2*Math.PI*0.6)*8;
  const HC=add(S,[0.18*u,-0.82*u]);
  const E1=add(S,[0.45*u,-0.75*u]), W1=add(E1,[0.35*u,-0.85*u+r]);
  let s=person({u,col:PLUM,backCol:INKP,hip:H,sh:S,k1:K1,a1:A1,t1:T1,k2:K2,a2:A2,t2:T2,e1:E1,w1:W1,e2:add(S,[-0.1*u,1.2*u]),w2:add(S,[0.1*u,2.25*u]),
    hem:[H[0]-0.5*u,H[0]+0.55*u,H[1]+1.5*u],flare:0.2*u,
    hairLong:[add(HC,[-0.2*u,-0.45*u]),add(HC,[-0.6*u,0.1*u]),add(HC,[-0.75*u,0.9*u+Math.sin(ph)*6]),add(HC,[-0.7*u,1.5*u])],
    dup:[add(S,[0.2*u,0.1*u]),add(S,[-0.1*u,0.8*u]),add(H,[-0.45*u,-0.3*u]),add(H,[-0.9*u,0.6*u+Math.sin(ph)*12])]});
  const sc=1+Math.sin(t*2*Math.PI*1.1)*0.12, sp=add(W1,[0.45*u,-0.5*u]);
  s+=`<g transform="translate(${f1(sp[0])} ${f1(sp[1])}) scale(${sc})"><path d="M0 -60 L16 -18 L60 -18 L24 8 L38 52 L0 26 L-38 52 L-24 8 L-60 -18 L-16 -18 Z" fill="${GOLD}"/></g>`;
  s+=circ(add(sp,[110,60]),9,GOLD)+circ(add(sp,[-80,-90]),7,GOLD)+circ(add(sp,[60,-140]),6,GOLD);
  return s;
}
function pregnant(t){
  const u=86, H=[0,-3.75*u], S=add(H,[0.02*u,-2.55*u]);
  const K1=pol(H,1.85*u,6),A1=pol(K1,1.85*u,-2),K2=pol(H,1.85*u,-4),A2=pol(K2,1.85*u,-1);
  const hb=1+Math.max(0,Math.sin(t*2*Math.PI*1.2))*0.2;
  const HC=add(S,[0.16*u,-0.82*u]);
  const bc=add(H,[0.5*u,-0.62*u]);
  let s=person({u,col:ROSE,backCol:'#9E4570',hip:H,sh:S,k1:K1,a1:A1,t1:add(A1,[0.32*u,0]),k2:K2,a2:A2,t2:add(A2,[0.32*u,0]),
    e1:add(S,[0.3*u,0.95*u]),w1:add(bc,[0.15*u,-0.05*u]),e2:add(S,[-0.3*u,0.9*u]),w2:add(H,[-0.3*u,-0.15*u]),
    belly:true,hem:[H[0]-0.5*u,H[0]+0.9*u,H[1]+1.5*u],flare:0.15*u,bun:true,tilt:8,
    dup:[add(S,[0.15*u,0.1*u]),add(S,[-0.2*u,0.9*u]),add(H,[-0.5*u,-0.2*u]),add(H,[-0.75*u,0.9*u])]});
  s+=`<path transform="translate(${f1(bc[0]+0.12*u)} ${f1(bc[1]-0.12*u)}) scale(${1.35*hb})" d="M0 22 C-30 2 -26 -22 -12 -24 C-5 -25 -1 -20 0 -16 C1 -20 5 -25 12 -24 C26 -22 30 2 0 22 Z" fill="${GOLD}"/>`;
  return s;
}
function mother(t){ // lifting baby above head
  const u=86, up=Math.sin(t*2*Math.PI*0.6)*0.25*u, H=[0,-3.75*u], S=add(H,[0.02*u,-2.55*u]);
  const K1=pol(H,1.85*u,12),A1=pol(K1,1.85*u,4),K2=pol(H,1.85*u,-10),A2=pol(K2,1.85*u,-6);
  const W=add(S,[0.45*u,-1.65*u-up]);
  let s=person({u,col:PLUM,backCol:INKP,hip:H,sh:S,k1:K1,a1:A1,t1:add(A1,[0.32*u,0]),k2:K2,a2:A2,t2:add(A2,[0.32*u,0]),
    e1:add(S,[0.55*u,-0.7*u-up*0.5]),w1:add(W,[0.15*u,0.1*u]),e2:add(S,[0.15*u,-0.8*u-up*0.5]),w2:add(W,[-0.12*u,0.15*u]),
    hem:[H[0]-0.5*u,H[0]+0.55*u,H[1]+1.5*u],flare:0.2*u,bun:true,tilt:-22,headDx:-0.05,
    dup:[add(S,[0.2*u,0.1*u]),add(S,[-0.15*u,0.85*u]),add(H,[-0.45*u,-0.25*u]),add(H,[-0.95*u,0.7*u])]});
  // baby held up, lying horizontal, face down toward mother
  const b=add(W,[0.05*u,-0.35*u]); const v=44;
  s+=shape([add(b,[-1.3*v,-0.1*v]),add(b,[-0.4*v,-0.6*v]),add(b,[0.8*v,-0.5*v]),add(b,[1.2*v,0.1*v]),add(b,[0.2*v,0.55*v]),add(b,[-1.0*v,0.4*v])],GOLD);
  s+=cap(add(b,[-1.0*v,0.1*v]),add(b,[-1.9*v,0.5*v+Math.sin(t*6)*6]),0.3*v,0.2*v,GOLD)+cap(add(b,[-0.9*v,-0.2*v]),add(b,[-1.8*v,-0.45*v]),0.28*v,0.18*v,GOLD);
  s+=cap(add(b,[0.4*v,0.3*v]),add(b,[0.6*v,1.1*v+Math.sin(t*5)*6]),0.22*v,0.16*v,GOLD);
  s+=head(add(b,[1.75*v,0.05*v]),1.45*v,GOLD,70);
  s+=`<path transform="translate(${f1(b[0]+150)} ${f1(b[1]-150+Math.sin(t*3)*8)}) scale(1.1)" d="M0 22 C-30 2 -26 -22 -12 -24 C-5 -25 -1 -20 0 -16 C1 -20 5 -25 12 -24 C26 -22 30 2 0 22 Z" fill="${GOLD}"/>`;
  return s;
}
function nani(t){ // bent slightly, walking stick, grandchild holding hand
  const u=82, ph=t*2*Math.PI*0.45, H=[0,-3.6*u], S=add(H,[0.4*u,-2.35*u]);
  const [[K1,A1,T1],[K2,A2,T2]]=walkLegs(H,u,ph,0.2,3.6);
  const stickTop=add(S,[0.75*u,1.35*u]);
  let s=`<path d="M${f1(stickTop[0])} ${f1(stickTop[1])} L${f1(stickTop[0]+0.2*u)} 0" stroke="#3A1029" stroke-width="12" stroke-linecap="round"/>`;
  // grandchild behind (gold), holding her back hand
  const v=66, h2=[-1.35*u,-1.6*v]; const [[k1,a1,t1],[k2,a2,t2]]=walkLegs(h2,v,ph+1,0.4,1.6); const s2=add(h2,[0.05*v,-1.15*v]);
  const handN=add(H,[-0.55*u,0.05*u]);
  s+=person({u:v,col:GOLD,backCol:GOLDD,hip:h2,sh:s2,k1,a1,t1,k2,a2,t2,e1:add(s2,[0.45*v,0.3*v]),w1:handN,e2:add(s2,[-0.1*v,0.6*v]),w2:add(s2,[-0.05*v,1.15*v]),
    hem:[h2[0]-0.5*v,h2[0]+0.52*v,h2[1]+0.6*v],flare:0.08*v,headDx:0.05});
  s+=person({u,col:ROSE,backCol:'#9E4570',hip:H,sh:S,k1:K1,a1:A1,t1:T1,k2:K2,a2:A2,t2:T2,e1:add(S,[0.45*u,0.75*u]),w1:stickTop,e2:add(S,[-0.45*u,0.95*u]),w2:handN,
    hem:[H[0]-0.5*u,H[0]+0.6*u,H[1]+1.55*u],flare:0.15*u,bun:true,tilt:14,headDx:0.15,
    dup:[add(S,[0.1*u,0.1*u]),add(S,[-0.35*u,0.6*u]),add(H,[-0.45*u,-0.4*u]),add(H,[-0.6*u,0.5*u])]});
  return s;
}

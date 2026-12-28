// Mera Bachcha cartoon figure library. Feet at (0,0), facing right, y negative is up.
const P='#6D1B4F',G='#F2A33A',GR='#6E5A63',CR='#F7E3C7',SK='#A86B4A',HAIR='#2B1B17',WH='#FFFFFF',PD='#8A2A66',INK='#3A1029',GRN='#5B8C3A',RED='#C0392B';
const L0=(x1,y1,x2,y2,w,c)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
const shoe=(x,w)=>`<ellipse cx="${x+w*0.35}" cy="${-w*0.3}" rx="${w*0.75}" ry="${w*0.38}" fill="${INK}"/>`;
const LEG=(x1,y1,x2,y2,w,c)=>L0(x1,y1,x2,y2,w,(c===P||c===PD)?'#4A0F35':c)+(y1===0?shoe(x1,w):'');
const ARM=(x1,y1,x2,y2,w,c,hand=true)=>L0(x1,y1,x2,y2,w,c)+(hand?`<circle cx="${x2}" cy="${y2}" r="${w*0.55}" fill="${SK}"/>`:'');
const PLA=(pts,w,c)=>{const e=pts[pts.length-1];return `<polyline points="${pts.map(p=>p.join(',')).join(' ')}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`+`<circle cx="${e[0]}" cy="${e[1]}" r="${w*0.55}" fill="${SK}"/>`;};
const PLL=(pts,w,c)=>{const e=pts[pts.length-1];return `<polyline points="${pts.map(p=>p.join(',')).join(' ')}" fill="none" stroke="${(c===P||c===PD)?'#4A0F35':c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`+`<ellipse cx="${e[0]+12}" cy="${e[1]-8}" rx="26" ry="13" fill="${INK}"/>`;};
const C=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const E=(x,y,rx,ry,c,rot=0)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}" transform="rotate(${rot} ${x} ${y})"/>`;
const PG=(pts,c)=>`<polygon points="${pts.map(p=>p.join(',')).join(' ')}" fill="${c}" stroke="${c}" stroke-width="18" stroke-linejoin="round"/>`;
const heart=(x,y,s,c=G)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 22 C-30 2 -26 -22 -12 -24 C-5 -25 -1 -20 0 -16 C1 -20 5 -25 12 -24 C26 -22 30 2 0 22 Z" fill="${c}"/>`;
const sw=(t,f,a,ph=0)=>Math.sin(t*f*2*Math.PI+ph)*a;
function face(x,y,r,dir=1,o={}){
  const eye=o.closed?`<path d="M${x+dir*r*0.28} ${y-r*0.05} q${dir*r*0.1} ${r*0.1} ${dir*r*0.2} 0" stroke="${HAIR}" stroke-width="${r*0.08}" fill="none" stroke-linecap="round"/>`:C(x+dir*r*0.38,y-r*0.05,r*0.09,HAIR);
  const mouth=o.open?E(x+dir*r*0.35,y+r*0.38,r*0.1,r*0.12,'#7A3030'):(o.sad?`<path d="M${x+dir*r*0.18} ${y+r*0.45} q${dir*r*0.2} ${-r*0.14} ${dir*r*0.4} 0" stroke="${HAIR}" stroke-width="${r*0.08}" fill="none" stroke-linecap="round"/>`:`<path d="M${x+dir*r*0.18} ${y+r*0.35} q${dir*r*0.2} ${r*0.18} ${dir*r*0.4} 0" stroke="${HAIR}" stroke-width="${r*0.09}" fill="none" stroke-linecap="round"/>`);
  return eye+mouth;
}
// ---- MAA (adult woman: plum kurta, bun, bindi, gold dupatta). o.arms: down|hold|lift|plate|spoon|tea|wave|open|cook
function maa(t,o={}){
  const col=o.col||P, hair=o.grey?'#E9E1DC':HAIR; let s='', front='';
  s+=LEG(-22,0,-16,-300,36,col)+LEG(24,0,18,-300,36,col);
  const a=o.arms||'down';
  // back arm
  if(a==='lift') s+=ARM(-36,-536,-60,-780-sw(t,0.7,40),28,col);
  else if(a==='hold'||a==='plate'||a==='cook') s+=ARM(-36,-536,40,-420,28,PD);
  else if(a==='open') s+=ARM(-36,-536,-150,-640,28,PD);
  else s+=ARM(-36,-536,-60,-360+sw(t,0.5,6),28,PD);
  s+=PG([[-80,-290],[80,-290],[44,-560],[-44,-560]],col)+`<path d="M-44 -550 L60 -420 L70 -300" stroke="${G}" stroke-width="24" fill="none" stroke-linecap="round"/>`;
  const hy=o.bow?-610:-628, hx=o.bow?12:0;
  s+=C(hx,hy,64,SK)+`<path d="M${hx-64} ${hy-12} A64 64 0 0 1 ${hx+64} ${hy-12} Q${hx+30} ${hy-58} ${hx-34} ${hy-52} Z" fill="${hair}"/>`+C(hx-58,hy-24,34,hair)+face(hx,hy+6,64,1,{closed:o.closed||a==='tea',open:o.open})+C(hx+30,hy-34,7,G);
  // front arm + props
  const up=sw(t,0.7,40);
  if(a==='lift'){ s+=ARM(36,-540,60,-780-up,28,col); s+=`<g transform="translate(0 ${-860-up})">`+E(0,0,74,46,WH)+C(-60,-20,40,SK)+face(-60,-16,40,-1)+C(-62,-58,9,HAIR)+L0(20,30,50,70,18,WH)+L0(40,24,74,52,18,WH)+`</g>`+heart(150,-1000+sw(t,0.9,12),1.1); }
  else if(a==='hold'){ const r=sw(t,0.5,6); s+=`<g transform="rotate(${r} 60 -440)">`+E(70,-440,92,46,WH,-8)+C(150,-470,38,SK)+face(150,-468,38,-1,{closed:o.babySleep})+C(158,-505,8,HAIR)+`</g>`+ARM(36,-540,120,-420,28,col); }
  else if(a==='plate'){ s+=ARM(36,-540,130,-430,28,col)+thali(190,-440,0.7); }
  else if(a==='cook'){ s+=pot(230,-330,1,t)+ARM(36,-540,150,-420,28,col)+L0(150,-420,215,-380,10,'#8B5A2B'); }
  else if(a==='spoon'){ s+=ARM(36,-540,150,-470,28,col)+L0(150,-470,215,-470,10,'#C9C3C7')+E(228,-470,18,11,'#C9C3C7'); }
  else if(a==='tea'){ s+=ARM(36,-540,70,-600,28,col)+cup(92,-612,0.8,t); }
  else if(a==='wave'){ s+=ARM(36,-540,120,-740+sw(t,1.2,14),28,col); }
  else if(a==='open'){ s+=ARM(36,-540,170,-640,28,col); }
  else s+=ARM(36,-540,60,-360,28,col);
  if(o.hearts) s+=heart(140,-760+sw(t,0.8,10),1.1)+heart(-130,-720+sw(t,0.8,10,1),0.8);
  return s;
}
function pregnant(t,o={}){
  const hb=1+Math.max(0,Math.sin(t*2*Math.PI*1.2))*0.18, col=o.col||P;
  return LEG(-20,0,-14,-300,36,col)+LEG(26,0,20,-300,36,col)+ARM(-34,-530,-50,-350,28,PD)+PG([[-70,-290],[90,-290],[40,-560],[-44,-560]],col)
   +E(64,-390,92,104,col)+`<path d="M-44 -550 L50 -440" stroke="${G}" stroke-width="22" fill="none" stroke-linecap="round"/>`
   +PLA([[30,-530],[110,-470],[120,-400]],28,PD)
   +C(0,-628,64,SK)+`<path d="M-64 -640 A64 64 0 0 1 64 -640 Q30 -686 -34 -680 Z" fill="${HAIR}"/>`+C(-58,-652,34,HAIR)+face(0,-622,64)+C(30,-662,7,G)+heart(74,-380,1.25*hb);
}
// woman reaching star (dreams)
function dreamer(t,o={}){
  const r=sw(t,0.6,10), col=o.col||P;
  let s=LEG(-22,0,-16,-300,36,col)+LEG(24,0,18,-300,36,col)+ARM(-36,-536,-60,-360,28,PD)+PG([[-80,-290],[80,-290],[44,-560],[-44,-560]],col)
   +`<path d="M-44 -550 L60 -420 L70 -300" stroke="${G}" stroke-width="24" fill="none" stroke-linecap="round"/>`+ARM(36,-540,120,-760+r,28,col)
   +C(0,-628,64,SK)+`<path d="M-64 -640 A64 64 0 0 1 64 -640 Q30 -686 -34 -680 Z" fill="${HAIR}"/>`+C(-58,-652,34,HAIR)+face(0,-622,64)+C(30,-662,7,G);
  s+=`<g transform="translate(150 ${-860+r}) scale(${1+sw(t,1.2,0.12)})">${STAR}</g>`+C(260,-760,10,G)+C(60,-900,8,G)+C(220,-940,6,G);
  return s;
}
const STAR=`<path d="M0 -60 L16 -18 L60 -18 L24 8 L38 52 L0 26 L-38 52 L-24 8 L-60 -18 L-16 -18 Z" fill="${G}"/>`;
// ---- PAPA. o.pose: down|finger|kneel|shoulders|bag|read|hold|wave
function papa(t,o={}){
  const pose=o.pose||'down', c='#6E5A63', cd='#5A4752'; let s='';
  const headAt=(x,y)=>C(x,y,66,SK)+`<path d="M${x-66} ${y-10} A66 66 0 0 1 ${x+66} ${y-10} Q${x+30} ${y-52} ${x-40} ${y-46} Z" fill="${o.grey?'#D9D2CF':HAIR}"/>`+face(x,y+8,66,1,{closed:o.closed})+`<path d="M${x-10} ${y+42} q32 16 64 0" stroke="${HAIR}" stroke-width="11" fill="none" stroke-linecap="round"/>`;
  if(pose==='kneel'){
    s+=PLL([[-20,-260],[-40,-70],[-150,-20]],48,cd)+`<rect x="-78" y="-580" width="156" height="340" rx="60" fill="${c}"/>`+PLL([[25,-260],[120,-250],[120,-4]],48,c);
    s+=ARM(-62,-530,40,-400,40,cd)+headAt(0,-660)+ARM(62,-530,o.spoon===false?150:190,o.spoon===false?-380:-330,40,c);
    if(o.spoon!==false) s+=L0(190,-330,250,-320,10,'#C9C3C7')+E(262,-318,18,11,'#C9C3C7');
    return s;
  }
  s+=LEG(-34,0,-22,-360,50,cd)+LEG(34,0,22,-360,50,c);
  const back={down:[-80,-400],finger:[-80,-400],shoulders:[-40,-900],bag:[-80,-400],read:[60,-560],hold:[30,-470],wave:[-80,-400]}[pose];
  s+=ARM(-62,-630,back[0],back[1]+(pose==='down'||pose==='finger'?sw(t,0.5,6):0),40,cd);
  if(pose==='shoulders'){ // child behind head first (legs in front later)
    const b=sw(t,0.8,6);
    s+=`<g transform="translate(0 ${b})">`+PG([[-48,-860],[48,-860],[30,-980],[-30,-980]],P)+ARM(28,-960,110,-1080+sw(t,1.2,16),22,P)+ARM(-28,-960,-100,-1070,22,PD)+C(0,-1030,50,SK)+`<path d="M-50 -1040 A50 50 0 0 1 50 -1040 Q20 -1076 -30 -1070 Z" fill="${HAIR}"/>`+C(-36,-1066,14,HAIR)+face(0,-1024,50,1,{open:true})+`</g>`;
  }
  s+=`<rect x="-78" y="-680" width="156" height="350" rx="60" fill="${c}"/>`+headAt(0,-760);
  if(pose==='shoulders'){ s+=LEG(-20,-850,30,-700,26,PD).replace(shoe(-20,26),'')+L0(20,-850,70,-710,26,'#4A0F35')+ARM(62,-630,70,-720,40,c); }
  else if(pose==='finger') s+=ARM(62,-630,128,-440,40,c);
  else if(pose==='bag') s+=ARM(62,-630,90,-400,40,c)+`<rect x="60" y="-400" width="110" height="150" rx="22" fill="${G}"/><path d="M80 -400 q35 -40 70 0" stroke="${GR}" stroke-width="10" fill="none"/>`;
  else if(pose==='read') s+=ARM(62,-630,110,-560,40,c)+diary(110,-575,0.9);
  else if(pose==='hold'){ const r=sw(t,0.5,6); s+=`<g transform="rotate(${r} 80 -500)">`+E(90,-500,96,48,WH,-8)+C(172,-530,40,SK)+face(172,-528,40,-1,{closed:o.babySleep})+C(178,-566,8,HAIR)+`</g>`+ARM(62,-630,150,-490,40,c); }
  else if(pose==='wave') s+=ARM(62,-630,140,-860+sw(t,1.2,14),40,c);
  else s+=ARM(62,-630,80,-400,40,c);
  if(o.hearts) s+=heart(150,-900+sw(t,0.8,10),1.2);
  return s;
}
// ---- children
function toddler(t,o={}){ // ~350 tall. o.arm: up|down|wave|eat|stop ; o.walk
  const st=o.walk?sw(t,1.3,12):0, col=o.col||P; let s='';
  s+=LEG(-18+st,0,-12,-130,30,col)+LEG(18-st,0,12,-130,30,col);
  s+=ARM(-28,-214,o.arm==='open'?-90:-52,o.arm==='open'?-300:-150,26,PD);
  s+=PG([[-58,-118],[58,-118],[34,-238],[-34,-238]],col);
  s+=C(0,-290,52,SK)+`<path d="M-52 -300 A52 52 0 0 1 52 -300 Q20 -336 -30 -330 Z" fill="${HAIR}"/>`+C(30,-346,14,HAIR)+face(0,-284,52,1,{open:o.arm==='eat'||o.open,sad:o.sad});
  const a=o.arm||'down';
  if(a==='up') s+=ARM(28,-216,o.reach?o.reach[0]:-62,o.reach?o.reach[1]:-438,26,col);
  else if(a==='wave') s+=ARM(28,-216,80,-380+sw(t,1.5,18),26,col);
  else if(a==='stop') s+=ARM(28,-216,95,-270,26,col);
  else if(a==='open') s+=ARM(28,-216,95,-300,26,col);
  else s+=ARM(28,-214,52,-150,26,col);
  if(o.bag) s+=`<rect x="-86" y="-250" width="44" height="100" rx="14" fill="${G}"/>`;
  return s;
}
function girl(t,o={}){ // ~520 tall. o.run
  const col=o.col||P;
  if(o.run){ const a=sw(t,1.6,1), lg=38*a;
    let s=PLL([[-10,-210],[-10-lg*1.2,-110],[-30-lg*1.8,-4]],34,PD)+PLL([[10,-210],[10+lg*1.2,-110],[30+lg*1.8,-4]],34,col);
    s+=`<rect x="-92" y="-390" width="54" height="120" rx="18" fill="${G}"/>`+PG([[-62,-200],[62,-200],[38,-380],[-38,-380]],col)+ARM(-30,-360,-70-lg,-250,26,PD)+ARM(30,-360,74+lg,-270,26,col);
    s+=C(6,-446,60,SK)+`<path d="M-54 -456 A60 60 0 0 1 66 -456 Q30 -500 -30 -494 Z" fill="${HAIR}"/>`+`<path d="M-50 -470 q-50 ${-10+sw(t,1.6,18)} -78 30" stroke="${HAIR}" stroke-width="26" fill="none" stroke-linecap="round"/>`+face(6,-440,60);
    return `<g transform="translate(0 ${-Math.abs(sw(t,1.6,14))})">${s}</g>`; }
  let s=LEG(-16,0,-10,-200,32,col)+LEG(18,0,12,-200,32,col)+(o.bag!==false?`<rect x="-92" y="-390" width="54" height="120" rx="18" fill="${G}"/>`:'')
   +ARM(-30,-360,-56,-240,26,PD)+PG([[-62,-200],[62,-200],[38,-380],[-38,-380]],col);
  s+=C(6,-446,60,SK)+`<path d="M-54 -456 A60 60 0 0 1 66 -456 Q30 -500 -30 -494 Z" fill="${HAIR}"/>`+`<path d="M-50 -470 q-50 ${-6+sw(t,0.8,6)} -70 34" stroke="${HAIR}" stroke-width="26" fill="none" stroke-linecap="round"/>`+face(6,-440,60,1,{open:o.open});
  s+=o.arm==='up'?ARM(30,-360,o.reach?o.reach[0]:-40,o.reach?o.reach[1]:-560,26,col):o.arm==='wave'?ARM(30,-360,100,-520+sw(t,1.4,16),26,col):ARM(30,-360,56,-240,26,col);
  if(o.kite) s+=kite(190,-760+sw(t,0.6,20),1,t)+L0(56,-240,180,-700,3,GR);
  return s;
}
function babyCrawl(t){ const a=sw(t,1.2,10);
  return E(0,-78,82,44,P)+ARM(52,-66,64+a,-10,28,P,false)+ARM(30,-66,40-a,-10,28,PD,false)+L0(-52,-62,-80-a,-8,30,'#4A0F35')+L0(-30,-62,-58+a,-6,30,'#4A0F35')
   +C(98,-118,50,SK)+`<path d="M60 -128 A40 40 0 0 1 140 -140 Q110 -175 70 -150 Z" fill="${HAIR}"/>`+face(98,-112,50)+C(80,-168,9,HAIR); }
function babyLie(t,o={}){ const k=sw(t,1.4,22);
  return E(0,-62,96,48,P)+L0(60,-80,130,-170+k,30,'#4A0F35')+L0(40,-70,140,-120-k,30,'#4A0F35')+ARM(-30,-90,-10,-190-k,24,P)+ARM(-50,-80,-90,-170+k,24,PD)
   +C(-130,-80,54,SK)+C(-176,-104,24,HAIR)+C(-150,-132,12,HAIR)+face(-130,-80,54,1,{open:o.open})+(o.roll?'':''); }
function babySit(t,o={}){ const a=sw(t,1,8);
  return PLL([[-20,-60],[60,-40],[100,-6]],34,P)+E(0,-120,62,74,P)+ARM(30,-150,o.arm==='up'?80:90,o.arm==='up'?-260+a:-90,24,P)+ARM(-30,-150,-70,-90+a,24,PD)
   +C(10,-240,56,SK)+`<path d="M-46 -248 A56 56 0 0 1 66 -248 Q30 -290 -30 -282 Z" fill="${HAIR}"/>`+C(16,-298,10,HAIR)+face(10,-234,56,1,{open:o.open})+(o.mess?C(60,-206,8,G)+C(44,-196,6,G)+C(70,-226,5,G):''); }
function nani(t,o={}){
  const col=o.col||P, st=sw(t,1,6); let s=LEG(-20,0,-10,-280,36,col)+LEG(26,0,24,-280,36,col);
  if(o.hold){ s+=ARM(-40,-500,40,-400,26,PD); }
  else s+=ARM(-40,-500,-110,-300+st,26,PD);
  s+=PG([[-80,-270],[80,-270],[36,-520],[-50,-520]],col)+`<path d="M-40 -510 L60 -400 L70 -290" stroke="${G}" stroke-width="22" fill="none" stroke-linecap="round"/>`;
  s+=C(16,-590,62,SK)+`<path d="M-46 -600 A62 62 0 0 1 78 -600 Q44 -646 -20 -640 Z" fill="#E9E1DC"/>`+C(-40,-620,32,'#E9E1DC')+face(16,-584,62,1,{closed:o.closed})+C(46,-622,7,G)+`<path d="M38 -600 h34" stroke="${HAIR}" stroke-width="5"/>`;
  if(o.hold){ const r=sw(t,0.5,6); s+=`<g transform="rotate(${r} 60 -400)">`+E(70,-400,86,42,WH,-8)+C(146,-428,36,SK)+face(146,-426,36,-1,{closed:true})+`</g>`+ARM(36,-500,120,-390,26,col); }
  else if(o.stick!==false) s+=ARM(36,-500,96,-330,26,col)+L0(110,0,96,-330,12,GR);
  else s+=ARM(36,-500,70,-330,26,col);
  return s;
}
// ---- icons (centred at x,y)
function thali(x,y,s=1){ return `<g transform="translate(${x} ${y}) scale(${s})">`+E(0,0,130,46,'#D9D2CF')+E(0,-6,118,38,'#EFEAE7')+E(-60,-14,30,13,G)+E(0,-24,30,13,GRN)+E(60,-14,30,13,RED)+E(10,8,46,16,'#E8C48A')+`</g>`; }
function tirangaThali(x,y,s=1){ return `<g transform="translate(${x} ${y}) scale(${s})">`+E(0,0,170,60,'#D9D2CF')+E(0,-8,154,50,'#EFEAE7')+E(-80,-10,40,18,'#F28C28')+E(0,-14,40,18,WH)+E(0,-14,40,18,'none')+`<ellipse cx="0" cy="-14" rx="40" ry="18" fill="#FFFFFF" stroke="#E5DED9" stroke-width="3"/>`+E(80,-10,40,18,'#3D8B3D')+`<circle cx="0" cy="-14" r="12" fill="none" stroke="#1F3A93" stroke-width="4"/>`+`</g>`; }
function pot(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s})">`+`<rect x="-70" y="-60" width="140" height="80" rx="24" fill="${GR}"/><rect x="-82" y="-66" width="164" height="16" rx="8" fill="#5A4752"/>`+[ -30,0,30].map((dx,i)=>`<path d="M${dx} -80 q-14 -25 0 -50 q14 -25 0 -50" stroke="#D9D2CF" stroke-width="7" fill="none" stroke-linecap="round" opacity="${0.4+0.4*Math.abs(Math.sin(t*2+i))}"/>`).join('')+`<rect x="-100" y="20" width="200" height="22" rx="8" fill="#8B5A2B"/></g>`; }
function cup(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-26" y="-30" width="52" height="56" rx="12" fill="${WH}"/><path d="M26 -16 q22 4 0 26" stroke="${WH}" stroke-width="9" fill="none"/>`+[-10,10].map((dx,i)=>`<path d="M${dx} -40 q-10 -15 0 -30 q10 -15 0 -30" stroke="#D9D2CF" stroke-width="5" fill="none" opacity="${0.3+0.5*Math.abs(Math.sin(t*2+i))}"/>`).join('')+`</g>`; }
function diary(x,y,s){ return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-60" y="-75" width="120" height="150" rx="14" fill="${G}"/><rect x="-46" y="-75" width="10" height="150" fill="#D98A1F"/>${heart(8,-6,1.3,P)}</g>`; }
function kite(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s}) rotate(${sw(t,0.5,8)})"><polygon points="0,-90 70,0 0,90 -70,0" fill="${G}"/><polygon points="0,-90 70,0 0,0" fill="#E07B39"/><path d="M0 90 q20 40 -10 80 q-25 30 10 60" stroke="${P}" stroke-width="6" fill="none"/></g>`; }
function moon(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M20 -70 A70 70 0 1 0 60 50 A56 56 0 1 1 20 -70 Z" fill="${G}"/><circle cx="90" cy="-60" r="7" fill="${G}" opacity="${0.5+0.5*Math.abs(Math.sin(t*2))}"/><circle cx="-90" cy="-90" r="5" fill="${G}"/></g>`; }
function sun(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s}) rotate(${t*10})">`+C(0,0,52,G)+[...Array(10)].map((_,i)=>`<line x1="0" y1="-70" x2="0" y2="-96" stroke="${G}" stroke-width="10" stroke-linecap="round" transform="rotate(${i*36})"/>`).join('')+`</g>`; }
function clock(x,y,s,label){ return `<g transform="translate(${x} ${y}) scale(${s})"><circle r="78" fill="${WH}" stroke="${P}" stroke-width="10"/><line x1="0" y1="0" x2="0" y2="-50" stroke="${P}" stroke-width="10" stroke-linecap="round"/><line x1="0" y1="0" x2="26" y2="-26" stroke="${P}" stroke-width="10" stroke-linecap="round"/><circle r="9" fill="${G}"/></g>`; }
function shield(x,y,s){ return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 -90 L76 -60 L70 20 Q60 70 0 96 Q-60 70 -70 20 L-76 -60 Z" fill="${GRN}"/><path d="M-30 4 L-6 30 L36 -22" stroke="${WH}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`; }
function thermo(x,y,s){ return `<g transform="translate(${x} ${y}) scale(${s}) rotate(20)"><rect x="-16" y="-100" width="32" height="150" rx="16" fill="${WH}" stroke="${P}" stroke-width="6"/><rect x="-6" y="-60" width="12" height="100" fill="${RED}"/><circle cy="60" r="28" fill="${RED}"/></g>`; }
function phoneX(x,y,s){ return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-50" y="-90" width="100" height="180" rx="18" fill="${INK}"/><rect x="-40" y="-72" width="80" height="136" rx="6" fill="#7FB3D5"/><circle r="70" fill="none" stroke="${RED}" stroke-width="14"/><line x1="-50" y1="-50" x2="50" y2="50" stroke="${RED}" stroke-width="14"/></g>`; }
function ladoo(x,y,s){ return `<g transform="translate(${x} ${y}) scale(${s})">`+E(0,30,120,30,'#D9D2CF')+C(-50,0,34,'#C68B3A')+C(20,-6,34,'#C68B3A')+C(-14,-44,34,'#D49A48')+[...Array(14)].map((_,i)=>C(-70+i*10,-10+((i*37)%40)-20,3,WH)).join('')+`</g>`; }
function bulb(x,y,s,t){ return `<g transform="translate(${x} ${y}) scale(${s})">`+heart(0,0,3+sw(t,1,0.3),G)+`</g>`; }
const ICON={thali,tirangaThali,pot,cup,diary,kite,moon,sun,clock,shield,thermo,phoneX,ladoo,star:(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s*(1+sw(t,1.2,0.1))})">${STAR}</g>`,heart:(x,y,s,t)=>heart(x,y+sw(t,0.8,10),s)};
const FIGS={maa,pregnant,dreamer,papa,toddler,girl,babyCrawl,babyLie,babySit,nani};

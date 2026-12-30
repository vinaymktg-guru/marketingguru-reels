// Mera Bachcha "Ghar ki Baat" illustrated character + set library (original drawings)
const SK='#C98D62',SKD='#B4774E',HR='#2A1C1A',NV='#1D2B57',NV2='#2C3F78',YL='#F6B73C',WH='#FFFDF8',CRM='#FBE9C6',INK='#241A2B';
const sn=(t,f,a,p=0)=>Math.sin((t*f+p)*6.2832)*a;
const mix=(a,b,u)=>a+(b-a)*u;
const El=(x,y,a,b,c,x2='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${x2}/>`;
const Rc=(x,y,w,h,r,c,x2='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" ${x2}/>`;
const Pt=(d,c,x2='')=>`<path d="${d}" fill="${c}" ${x2}/>`;
const Ln=(d,c,w,x2='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x2}/>`;
const G=(x,y,s,b,r=0)=>`<g transform="translate(${x} ${y}) scale(${s}) rotate(${r})">${b}</g>`;
const KIND={
 maa:{L:330,B:265,hr:90,sw:70,top:'#F0A92E',topD:'#D98F1C',leg:NV,hair:'bun',long:1,arm:30},
 papa:{L:350,B:285,hr:92,sw:92,top:'#4C74C4',topD:'#3B5EA6',leg:'#E6D6B8',hair:'short',beard:1,arm:36},
 beta:{L:190,B:175,hr:90,sw:54,top:'#FFFDF8',topD:'#DDE2EE',leg:NV2,hair:'messy',shorts:1,arm:24,kid:1},
 beti:{L:200,B:180,hr:90,sw:52,top:'#F6C445',topD:'#DBA322',leg:SK,hair:'pig',frock:1,arm:23,kid:1},
 chhota:{L:120,B:135,hr:84,sw:44,top:'#E9705A',topD:'#C9553F',leg:NV2,hair:'tuft',shorts:1,arm:22,kid:1},
 teen:{L:305,B:235,hr:87,sw:62,top:'#D9695A',topD:'#B94F41',leg:'#3A4C82',hair:'longh',arm:26},
 dost:{L:190,B:175,hr:88,sw:54,top:'#6FAE8C',topD:'#548F6F',leg:'#6B4A3A',hair:'messy',shorts:1,arm:24,kid:1},
 dada:{L:320,B:260,hr:90,sw:80,top:'#F4EAD2',topD:'#DDCFAE',leg:'#FFFDF8',hair:'bald',grey:1,glass:1,mou:1,long:1,arm:32},
 dadi:{L:300,B:245,hr:88,sw:72,top:'#F3EBDD',topD:'#D9CDB8',leg:'#F3EBDD',hair:'bun',grey:1,glass:1,long:1,saree:1,arm:30},
 guest:{L:340,B:270,hr:90,sw:82,top:'#7D9C73',topD:'#63825A',leg:'#5B4A42',hair:'short',arm:34}
};
const POSE={down:[1.45,1.1],front:[.42,.72],up:[1.6,-1.25],wave:[2.1,-.75],hip:[1.25,.95],chin:[.35,-.2],face:[.5,-.52],reach:[2.7,.35],wide:[2.9,.05],low:[2.0,1.25],point:[2.8,-.15],hug:[2.3,.2],table:[.95,.78],ear:[1.3,-.45],chest:[.25,.35],clap:[.12,.3],across:[-1.6,.35],pull:[2.6,.85]};
function limb(sx,sy,hx,hy,l1,l2,bend,w,c,hand=SK){ let dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy)||1,m=(l1+l2)*.995; if(d>m){hx=sx+dx*m/d;hy=sy+dy*m/d;dx=hx-sx;dy=hy-sy;d=m;}
 const a=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-a*a)); const ex=sx+dx*a/d-dy*h/d*bend, ey=sy+dy*a/d+dx*h/d*bend;
 return [Ln(`M${sx} ${sy} Q${mix(sx,ex,.6)} ${mix(sy,ey,.6)} ${ex} ${ey} L${mix(ex,hx,.55)} ${mix(ey,hy,.55)}`,c,w)+Ln(`M${mix(ex,hx,.6)} ${mix(ey,hy,.6)} L${hx} ${hy}`,hand,w*.72)+El(hx,hy,w*.56,w*.56,hand),hx,hy]; }
function head(k,t,e,o,hr){ const K=KIND[k],look=o.look||0,g=K.grey?'#E4DEDA':HR,ph=(o.ph||0); let s='',x=look*hr*.16;
 const blink=((t+ph*1.7)%3.4)<.13, tk=o.talk?Math.abs(sn(t,3.1,1,ph)):0;
 // back hair
 if(K.hair==='bun') s+=El(-hr*.25*(look||1),-hr*.95,hr*.5,hr*.42,g)+El(0,-hr*.1,hr*1.08,hr*1.04,g);
 if(K.hair==='pig') s+=[-1,1].map(q=>G(q*hr*1.02,-hr*.05,1,El(q*12,hr*.42,hr*.27,hr*.58,HR)+El(0,-6,17,13,YL)+El(q*18,-10,15,11,YL),q*-(12+sn(t,.8,4,ph)))).join('')+El(0,-hr*.1,hr*1.06,hr*1.02,HR);
 if(K.hair==='longh') s+=Pt(`M${-hr*1.1} ${-hr*.2} Q${-hr*1.3} ${hr*1.5} ${-hr*.75} ${hr*1.7} L${hr*.75} ${hr*1.7} Q${hr*1.3} ${hr*1.5} ${hr*1.1} ${-hr*.2} Z`,HR)+El(0,-hr*.15,hr*1.1,hr*1.03,HR);
 if(['short','messy','tuft'].includes(K.hair)) s+=El(0,-hr*.18,hr*1.03,hr*.98,HR);
 // ears + face
 s+=[-1,1].map(q=>El(q*hr*.95+x*.3,hr*.08,hr*.17,hr*.22,SKD)).join('')+Pt(`M${-hr*.93} ${-hr*.15} C${-hr*.95} ${hr*.62} ${-hr*.5} ${hr*.98} 0 ${hr*.98} C${hr*.5} ${hr*.98} ${hr*.95} ${hr*.62} ${hr*.93} ${-hr*.15} C${hr*.93} ${-hr*.85} ${-hr*.93} ${-hr*.85} ${-hr*.93} ${-hr*.15} Z`,'url(#skin)');
 if(K.beard) s+=Pt(`M${-hr*.92} ${hr*.05} C${-hr*.95} ${hr*.68} ${-hr*.5} ${hr*1.05} 0 ${hr*1.05} C${hr*.5} ${hr*1.05} ${hr*.95} ${hr*.68} ${hr*.92} ${hr*.05} C${hr*.75} ${hr*.5} ${hr*.5} ${hr*.36} 0 ${hr*.36} C${-hr*.5} ${hr*.36} ${-hr*.75} ${hr*.5} ${-hr*.92} ${hr*.05} Z`,HR,'opacity=".9"');
 // front hair
 if(K.hair==='bun'||K.hair==='longh') s+=Pt(`M${-hr*1.02} ${hr*.12} C${-hr*1.1} ${-hr*1.1} ${hr*1.1} ${-hr*1.1} ${hr*1.02} ${hr*.12} C${hr*.92} ${-hr*.35} ${hr*.45} ${-hr*.6} ${hr*.05} ${-hr*.72} C${-hr*.4} ${-hr*.6} ${-hr*.92} ${-hr*.35} ${-hr*1.02} ${hr*.12} Z`,g);
 if(K.hair==='pig') s+=Pt(`M${-hr} ${hr*.05} C${-hr*1.05} ${-hr*1.12} ${hr*1.05} ${-hr*1.12} ${hr} ${hr*.05} C${hr*.85} ${-hr*.3} ${hr*.6} ${-hr*.42} 0 ${-hr*.4} C${-hr*.6} ${-hr*.42} ${-hr*.85} ${-hr*.3} ${-hr} ${hr*.05} Z`,HR);
 if(K.hair==='short') s+=Pt(`M${-hr*.98} ${-hr*.02} C${-hr*1.1} ${-hr*1.25} ${hr*1.1} ${-hr*1.3} ${hr*.98} ${-hr*.02} C${hr*.9} ${-hr*.4} ${hr*.6} ${-hr*.55} ${hr*.2} ${-hr*.56} C${-hr*.3} ${-hr*.55} ${-hr*.8} ${-hr*.62} ${-hr*.98} ${-hr*.02} Z`,HR);
 if(K.hair==='messy') s+=Pt(`M${-hr} ${-hr*.02} C${-hr*1.15} ${-hr*.8} ${-hr*.8} ${-hr*1.25} ${-hr*.3} ${-hr*1.12} L${-hr*.2} ${-hr*1.32} L${hr*.05} ${-hr*1.14} L${hr*.3} ${-hr*1.3} L${hr*.42} ${-hr*1.05} C${hr*1} ${-hr*1} ${hr*1.1} ${-hr*.5} ${hr} ${-hr*.02} C${hr*.85} ${-hr*.45} ${hr*.6} ${-hr*.4} ${hr*.42} ${-hr*.55} C${hr*.2} ${-hr*.3} ${-hr*.1} ${-hr*.35} ${-hr*.25} ${-hr*.52} C${-hr*.45} ${-hr*.35} ${-hr*.85} ${-hr*.4} ${-hr} ${-hr*.02} Z`,HR);
 if(K.hair==='tuft') s+=Pt(`M${-hr*.98} ${-hr*.12} C${-hr*1} ${-hr*1.05} ${hr} ${-hr*1.05} ${hr*.98} ${-hr*.12} C${hr*.7} ${-hr*.6} ${-hr*.7} ${-hr*.6} ${-hr*.98} ${-hr*.12} Z`,HR)+Ln(`M0 ${-hr*.95} q-8 -34 14 -44 M6 ${-hr*.95} q14 -20 34 -22`,HR,12);
 if(K.hair==='bald') s+=[-1,1].map(q=>El(q*hr*.95,-hr*.1,hr*.2,hr*.36,g)).join('');
 // eyes
 const ey=hr*.1, ex=hr*.4, er=K.kid?hr*.185:hr*.155, br=g==='#E4DEDA'?'#BDB4B0':HR;
 const shut=blink||e==='calm'||e==='laugh'||e==='sleep';
 [-1,1].forEach(q=>{ const cx=q*ex+x; if(shut) s+=(e==='laugh'||e==='calm')?Ln(`M${cx-er} ${ey+4} Q${cx} ${ey-er*1.1} ${cx+er} ${ey+4}`,HR,hr*.07):Ln(`M${cx-er} ${ey} Q${cx} ${ey+er*.8} ${cx+er} ${ey}`,HR,hr*.07);
  else { const dy=(e==='sad'||e==='down')?er*.28:0, lx=look*er*.35; s+=El(cx,ey,er*1.02,er*1.2,'#fff')+El(cx+lx,ey+dy,er*.68,er*.8,'#3A241C')+El(cx+lx,ey+dy,er*.36,er*.44,'#120A0A')+El(cx+lx-er*.22,ey+dy-er*.3,er*.22,er*.24,'#fff')+Ln(`M${cx-er*1.08} ${ey-er*.55} Q${cx} ${ey-er*(e==='down'?1.0:1.65)} ${cx+er*1.08} ${ey-er*.55}`,HR,hr*.055);
   if(e==='moist') s+=El(cx,ey+er*.95,er*.6,er*.2,'#BFE3FF','opacity=".9"'); }
  const by=ey-hr*.36, tl={sad:-9,moist:-8,worry:-11,angry:11,wow:-2,down:-5}[e]||0, up=(e==='wow')?-9:0;
  s+=Ln(`M${cx-q*er*1.0} ${by+up+tl} Q${cx} ${by+up-7} ${cx+q*er*1.05} ${by+up-tl*.6}`,br,hr*.075);
  if(e==='cry') {} });
 if(e==='sad'&&o.tear||o.tear) s+=El(-ex+x-2,ey+er*1.3+((t*50)%46),7,11,'#A9DBFF');
 s+=[-1,1].map(q=>El(q*hr*.58+x*.7,hr*.42,hr*.17,hr*.1,'#E5684F','opacity=".28"')).join('')+Ln(`M${x*1.3-4} ${hr*.3} q7 7 13 0`,SKD,hr*.05);
 const my=hr*.6,mx=x*1.1;
 if(K.mou) s+=Pt(`M${mx} ${hr*.42} C${mx-20} ${hr*.36} ${mx-46} ${hr*.48} ${mx-52} ${hr*.62} C${mx-30} ${hr*.6} ${mx-10} ${hr*.58} ${mx} ${hr*.54} C${mx+10} ${hr*.58} ${mx+30} ${hr*.6} ${mx+52} ${hr*.62} C${mx+46} ${hr*.48} ${mx+20} ${hr*.36} ${mx} ${hr*.42} Z`,'#EFEAE6');
 const mo=K.mou?my+9:my;
 if(o.talk) s+=El(mx,mo+2,hr*.15,hr*(.04+.13*tk),'#7E2A2A');
 else if(e==='laugh'||e==='joy') s+=Pt(`M${mx-hr*.27} ${mo-6} Q${mx} ${mo+hr*.42} ${mx+hr*.27} ${mo-6} Z`,'#8A2D2D')+Pt(`M${mx-hr*.22} ${mo-4} L${mx+hr*.22} ${mo-4} L${mx+hr*.17} ${mo+7} L${mx-hr*.17} ${mo+7} Z`,'#fff');
 else if(e==='sad'||e==='worry'||e==='down') s+=Ln(`M${mx-hr*.16} ${mo+8} Q${mx} ${mo-6} ${mx+hr*.16} ${mo+8}`,'#7E2A2A',hr*.06);
 else if(e==='wow') s+=El(mx,mo+3,hr*.1,hr*.13,'#7E2A2A');
 else if(e==='angry'||e==='shut') s+=Ln(`M${mx-hr*.16} ${mo+2} L${mx+hr*.16} ${mo+2}`,'#7E2A2A',hr*.07);
 else s+=Ln(`M${mx-hr*.22} ${mo-3} Q${mx} ${mo+hr*.19} ${mx+hr*.22} ${mo-3}`,'#7E2A2A',hr*.065);
 if(k==='maa'||k==='dadi') s+=El(x*.9,-hr*.27,7,8,'#A5243D');
 if(k==='maa'||k==='teen'||k==='beti') s+=[-1,1].map(q=>El(q*hr*.97,hr*.32,6,6,YL)).join('');
 if(K.glass) s+=[-1,1].map(q=>`<circle cx="${q*ex+x}" cy="${ey+2}" r="${er*1.75}" fill="#fff" fill-opacity=".14" stroke="#6B5344" stroke-width="5"/>`).join('')+Ln(`M${x-ex+er*1.75} ${ey} Q${x} ${ey-8} ${x+ex-er*1.75} ${ey}`,'#6B5344',5);
 if(o.helmet) s+=Pt(`M${-hr*1.12} ${-hr*.22} C${-hr*1.15} ${-hr*1.5} ${hr*1.15} ${-hr*1.5} ${hr*1.12} ${-hr*.22} Q0 ${-hr*.55} ${-hr*1.12} ${-hr*.22} Z`,'#2F6FB8')+Ln(`M${-hr*.5} ${-hr*1.05} Q0 ${-hr*1.3} ${hr*.5} ${-hr*1.05}`,YL,12)+Ln(`M${-hr*.95} ${-hr*.2} Q${-hr*.7} ${hr*.9} 0 ${hr*1.02} Q${hr*.7} ${hr*.9} ${hr*.95} ${-hr*.2}`,'#24508A',6);
 return s; }
// o: x,y,s,pose [L,R], e, look, talk, sit:'stand|kneel|chair|floor|lie', hold(prop), tilt, tear
function person(k,t,o){ const K=KIND[k]; let {L,B,hr,sw}=K; const br=sn(t,.28,3,o.ph||0), sit=o.sit||'stand';
 const hop=o.hop?-Math.abs(sn(t,1.1,24,o.ph||0)):0; let hip=-L, s='', legs=''; const lw=K.kid?34:46, c=K.leg;
 const shoe=(x,y)=>El(x,y-9,lw*.72,15,K.kid?'#3A2B33':'#4B352B');
 if(sit==='stand'){ const w=o.walk?sn(t,.9,26):0; legs=[[-1,w],[1,-w]].map(([q,d])=>Ln(`M${q*sw*.42} ${hip-6} L${q*sw*.42+d*.4} ${hip*.5} L${q*sw*.44+d} -16`,K.shorts||K.frock?SK:c,lw*(K.shorts||K.frock?.72:1))+(K.shorts?Ln(`M${q*sw*.44} ${hip-4} L${q*sw*.46+d*.3} ${hip*.55}`,c,lw*1.15):'')+shoe(q*sw*.46+d,0)).join(''); }
 else if(sit==='kneel'){ hip=-L*.42; legs=Ln(`M${-sw*.4} ${hip} L${-sw*1.1} -24 L${-sw*1.9} -18`,c,lw)+Ln(`M${sw*.4} ${hip} L${sw*1.15} ${hip-6} L${sw*1.15} -16`,c,lw)+shoe(sw*1.25,0); }
 else if(sit==='floor'){ hip=-46; legs=Ln(`M${-sw*.5} -40 L${-sw*1.75} -34 L${-sw*.2} -20`,K.frock||K.shorts?SK:c,lw)+Ln(`M${sw*.5} -40 L${sw*1.75} -34 L${sw*.2} -18`,K.frock||K.shorts?SK:c,lw); if(K.shorts) legs+=Ln(`M${-sw*.4} -44 L${-sw*1.2} -38`,c,lw*1.15)+Ln(`M${sw*.4} -44 L${sw*1.2} -38`,c,lw*1.15); }
 else if(sit==='chair'){ const h=o.sh||190; hip=-h; legs=[-1,1].map(q=>Ln(`M${q*sw*.5} ${hip} L${q*sw*.85} ${hip+34} L${q*sw*.8} ${Math.min(-14,hip+L*.62)}`,K.frock||K.shorts?SK:c,lw)+(K.shorts?Ln(`M${q*sw*.5} ${hip} L${q*sw*.82} ${hip+30}`,c,lw*1.15):'')+shoe(q*sw*.86,Math.min(0,hip+L*.62+14))).join(''); }
 const sh=hip-B+br*.6, hy=sh-hr*.92-8+br; const [pl,pr]=o.pose||[POSE.down,POSE.down];
 const l1=B*.56,l2=B*.54;
 const HX=q=>q<0?-pl[0]*sw:pr[0]*sw, HY=q=>sh+22+(q<0?pl[1]:pr[1])*B*.92+((q<0?o.wl:o.wr)?sn(t,1.6,18):0);
 const bl=(p)=>(p[1]<-.3?-1:(Math.abs(p[0])>2&&p[1]<1)?-1:1), A1=limb(-sw*.86,sh+26,HX(-1),HY(-1),l1,l2,bl(pl)*(pl[0]<-.5?1:1),K.arm,K.topD), A2=limb(sw*.86,sh+26,HX(1),HY(1),l1,l2,-bl(pr)*(pr[0]<-.5?1:1),K.arm,K.topD);
 // torso
 const hem=K.long&&sit==='stand'?hip+L*.42:K.frock&&sit!=='floor'?hip+(sit==='stand'?L*.4:34):hip+18, hw=K.long?sw*1.32:K.frock?sw*1.65:sw*1.06;
 let body=Pt(`M${-sw*.62} ${sh} Q${-sw*1.08} ${sh+6} ${-sw*1.02} ${sh+62} L${-hw} ${hem} Q0 ${hem+20} ${hw} ${hem} L${sw*1.02} ${sh+62} Q${sw*1.08} ${sh+6} ${sw*.62} ${sh} Q0 ${sh+26} ${-sw*.62} ${sh} Z`,K.top)+Pt(`M${sw*.35} ${sh+14} Q${sw*1.05} ${sh+10} ${sw*1.02} ${sh+62} L${hw} ${hem} Q${sw*.8} ${hem+14} ${sw*.45} ${hem+15} Z`,K.topD,'opacity=".55"');
 if(k==='maa') body+=Ln(`M${-sw*.6} ${sh+8} Q${-sw*.2} ${sh+B*.5} ${sw*.5} ${sh+B*.72} L${sw*.85} ${hem-22}`,NV2,34)+Ln(`M${-sw*.6} ${sh+8} Q${-sw*.2} ${sh+B*.5} ${sw*.5} ${sh+B*.72} L${sw*.85} ${hem-22}`,YL,4,'transform="translate(14 -6)"');
 if(k==='dadi') body+=Ln(`M${-sw*.7} ${sh+8} Q0 ${sh+B*.6} ${sw*.95} ${hem-16}`,NV2,16)+Ln(`M${-hw+4} ${hem-10} Q0 ${hem+12} ${hw-4} ${hem-10}`,NV2,14);
 if(k==='beta') body+=Pt(`M-20 ${sh+8} L0 ${sh+30} L20 ${sh+8} L6 ${sh+22} L10 ${sh+92} L0 ${sh+106} L-10 ${sh+92} L-6 ${sh+22} Z`,NV2);
 if(k==='papa'||k==='dada'||k==='guest') body+=Ln(`M0 ${sh+18} L0 ${sh+100}`,K.topD,6)+[40,66,92].map(y=>El(0,sh+y,4,4,WH)).join('');
 if(k==='beti') body+=El(0,sh+18,sw*.62,16,WH)+[[-24,80],[22,112],[-8,150],[34,165]].map(([a,b])=>El(a,sh+b,7,7,WH,'opacity=".8"')).join('');
 if(k==='teen') body+=Ln(`M-16 ${sh+22} L-20 ${sh+70} M16 ${sh+22} L20 ${sh+70}`,WH,5);
 if(o.bag) s+=Rc(-sw*1.35,sh+20,sw*2.7,B*.78,34,YL)+Rc(-sw*1.35,sh+20,sw*2.7,40,20,'#D98F1C');
 const neck=Ln(`M0 ${sh+6} L0 ${hy+hr*.7}`,SKD,K.kid?34:42);
 const H=G(0,hy,1,head(k,t,o.e||'smile',o,hr),(o.tilt||0)+sn(t,.22,1.6,o.ph||0));
 const back=o.backarms?A1[0]+A2[0]:'', fr=o.backarms?'':A1[0]+A2[0];
 let hold=''; if(o.hold){ const [n,ss,w]=o.hold, hx=w==='L'?A1[1]:w==='R'?A2[1]:(A1[1]+A2[1])/2, yy=w==='L'?A1[2]:w==='R'?A2[2]:(A1[2]+A2[2])/2; hold=G(hx,yy,ss,PROP[n](t,o)); }
 s=((o.sh||0)>=300?'':El(0,4,sw*1.9,16,'#0B1230','opacity=".22"'))+G(0,hop,1,back+s+legs+neck+body+(o.holdBack?hold:'')+(fr&&!o.armsFront?fr:'')+H+(o.armsFront?fr:'')+(o.holdBack?'':hold));
 return `<g transform="translate(${o.x} ${o.y||1560}) scale(${(o.s||1)*(o.flip?-1:1)} ${o.s||1})">${s}</g>`; }
// ---- props, centred on 0,0
const steel='url(#steel)';
const PROP={
 none:()=>'',
 tiffin:()=>Rc(-82,-62,164,58,14,steel)+Rc(-82,-2,164,62,16,steel)+Rc(-90,-10,180,14,7,'#B8C2D2')+Ln('M-60 -62 Q0 -112 60 -62','#A8B3C5',10)+Rc(-96,-36,12,60,6,'#8E9AB0')+Rc(84,-36,12,60,6,'#8E9AB0'),
 tiffinHalf:()=>El(0,0,150,96,'#A8B3C5')+El(0,-6,140,86,'#EEF2F7')+El(0,0,122,70,'#CDD5E0')+Pt('M-104 -8 Q-60 -66 0 -58 L-6 48 Q-80 48 -104 -8 Z','#E8B873')+Ln('M-86 -8 Q-50 -44 -12 -42 M-70 22 Q-44 -4 -10 0','#C98F45',6)+[[30,-20],[58,-2],[34,14],[66,22],[88,-6],[52,-30]].map(([x,y],i)=>El(x,y,17,13,i%2?'#F2C641':'#DFA62B')).join('')+[[44,4],[78,10],[26,30]].map(([x,y])=>El(x,y,7,5,'#5E9A46')).join(''),
 tiffinLeft:()=>El(0,0,150,96,'#A8B3C5')+El(0,-6,140,86,'#EEF2F7')+El(0,0,122,70,'#CDD5E0')+Pt('M-70 6 Q-46 -28 -14 -16 L-20 26 Q-54 34 -70 6 Z','#E8B873')+El(36,18,15,11,'#F2C641'),
 tiffinNew:()=>El(0,0,150,96,'#A8B3C5')+El(0,-6,140,86,'#EEF2F7')+El(0,0,122,70,'#CDD5E0')+[-24,6].map(y=>Rc(-98,y,104,28,14,'#E8B873')+El(4,y+14,10,13,'#6DA34D')).join('')+[0,1,2,3].map(i=>G(58+(i%2)*32,-22+Math.floor(i/2)*34,1,Pt('M-20 8 Q0 -26 20 8 Q0 18 -20 8 Z','#F58A2C')+Ln('M-10 5 Q0 -12 10 5','#FFC079',4))).join(''),
 note:(t,o)=>G(0,0,1,Rc(-120,-78,240,156,8,'#FFF9E8')+[-44,-14,16,46].map(y=>Ln(`M-104 ${y} L104 ${y}`,'#C9DAF0',3)).join('')+`<text x="0" y="${o.t2?-6:14}" text-anchor="middle" font-family="D" font-weight="700" font-size="${o.fs||33}" fill="#2B3F8A">${o.txt||''}</text>`+(o.t2?`<text x="0" y="42" text-anchor="middle" font-family="D" font-weight="700" font-size="${o.fs||33}" fill="#2B3F8A">${o.t2}</text>`:''),-4),
 laptop:()=>Pt('M-120 -100 L120 -100 L130 20 L-130 20 Z','#39476F')+Pt('M-106 -88 L106 -88 L114 8 L-114 8 Z','#BFE0FF')+[-66,-40,-14].map((y,i)=>Rc(-86,y,120-i*26,12,6,'#7CA6D8')).join('')+Pt('M-140 20 L140 20 L160 44 L-160 44 Z','#8C98B5'),
 ball:()=>El(0,0,42,42,'#E9584A')+Ln('M-40 -8 Q0 14 40 -8 M-8 -41 Q10 0 -8 41','#FFF3DA',6),
 report:()=>Rc(-90,-120,180,240,10,'#FFFDF4')+Rc(-90,-120,180,44,10,NV2)+`<text x="0" y="-88" text-anchor="middle" font-family="D" font-weight="700" font-size="26" fill="#fff">रिपोर्ट कार्ड</text>`+[-50,-18,14,46].map((y,i)=>Rc(-70,y,86,12,6,'#C7D0E4')+Rc(38,y-4,34,20,6,i===1?'#F2A19A':'#CBE3C6')).join('')+El(0,90,24,16,'#F6D58A'),
 bottleFull:()=>Rc(-46,-96,92,196,26,'#9FD3F5','opacity=".95"')+Rc(-46,-70,92,170,26,'#4FA6E0','opacity=".75"')+Rc(-34,-60,14,130,7,'#fff','opacity=".5"')+Rc(-36,-126,72,38,12,NV2)+Ln('M20 -126 Q46 -160 58 -122',NV2,9)+Rc(-46,6,92,36,0,YL),
 drawing:()=>Rc(-120,-92,240,184,8,'#FFFDF4')+El(-14,6,52,38,'#4C8FD0')+El(40,-26,28,26,'#4C8FD0')+Pt('M64 -30 L92 -22 L64 -14 Z','#F39A2B')+El(46,-32,5,5,'#111')+Pt('M-60 0 L-104 -26 L-96 20 Z','#2F6FB8')+Pt('M-20 -4 Q-34 -54 -58 -44 Q-36 -10 -20 16 Z','#7CB6EA')+Ln('M-14 44 L-18 66 M6 44 L6 66','#F39A2B',6)+El(-86,-64,20,20,'#F9C440')+Ln('M-110 78 Q0 62 110 78','#6DA34D',9),
 glassMilk:()=>Pt('M-40 -70 L40 -70 L32 70 L-32 70 Z','#E8F1FA','opacity=".9"')+Pt('M-37 -40 L37 -40 L31 64 L-31 64 Z','#fff'),
 spill:()=>Pt('M-190 20 C-210 -24 -110 -46 -40 -34 C30 -60 150 -44 180 -4 C214 34 110 58 30 46 C-40 70 -170 62 -190 20 Z','#fff')+Pt('M-130 14 C-120 -10 -60 -20 -20 -10 C-50 6 -90 26 -130 14 Z','#EAF1F8')+G(96,-46,1,Pt('M-70 -38 L66 -30 L66 30 L-70 40 Z','#DCEAF6','opacity=".9"')+El(-70,1,13,39,'#C3D6E8'),8),
 thali:()=>El(0,8,150,60,'#8E9AB0')+El(0,0,148,58,steel)+El(0,-4,124,44,'#E8EDF4')+El(-62,-18,34,17,'#F2C641')+El(0,-28,34,16,'#5E9A46')+El(62,-18,34,17,'#FFFDF8')+El(-30,14,44,18,'#E8B873')+El(48,14,36,15,'#fff'),
 dalchawal:()=>El(0,8,170,74,'#8E9AB0')+El(0,0,168,72,steel)+El(0,-4,142,56,'#E8EDF4')+El(-34,-8,74,34,'#fff')+[...Array(18)].map((_,i)=>El(-86+(i*31)%104,-26+(i*17)%36,7,3.4,'#EDE7D6')).join('')+Pt('M-62 -22 Q-20 -46 22 -18 Q34 4 -6 12 Q-54 12 -62 -22 Z','#F2B52E')+El(74,-22,32,16,'#5E9A46')+El(78,18,32,16,'#fff')+El(78,16,24,10,'#F3F0E6'),
 thaliYellow:()=>El(0,8,170,74,'#8E9AB0')+El(0,0,168,72,steel)+El(0,-4,142,56,'#E8EDF4')+El(-54,-12,50,24,'#F2C641')+El(48,-14,50,24,'#EDB93A')+El(0,22,58,20,'#F0CF6E'),
 thaliRang:()=>El(0,8,170,74,'#8E9AB0')+El(0,0,168,72,steel)+El(0,-4,142,56,'#E8EDF4')+El(-78,-10,30,17,'#E4572E')+El(-26,-32,32,16,'#4F9A41')+El(34,-32,32,16,'#8E2C6B')+El(84,-8,30,17,'#F2C641')+El(-34,18,46,18,'#E8B873')+El(38,20,38,16,'#fff'),
 palak:()=>El(0,8,150,60,'#8E9AB0')+El(0,0,148,58,steel)+El(0,-4,124,44,'#E8EDF4')+El(-34,-6,60,24,'#E8B873')+Pt('M36 2 Q30 -44 76 -40 Q98 -10 62 10 Z','#3F8A3B')+Ln('M44 0 Q58 -18 74 -32','#9CCB7A',5),
 fruit:()=>El(0,16,130,42,'#7E90B8')+El(0,10,126,38,'#F5F7FB')+[-70,-24,22].map((x,i)=>Pt(`M${x} 6 Q${x+22} -44 ${x+46} 6 Q${x+22} 18 ${x} 6 Z`,['#F2D8C2','#F58A2C','#F2D8C2'][i])+Ln(`M${x} 6 Q${x+22} 18 ${x+46} 6`,['#C93B3B','#E06C14','#C93B3B'][i],7)).join('')+[60,78,68].map((x,i)=>El(x,-8+i*9,13,13,'#6B3F8C')).join(''),
 book:()=>Pt('M0 -70 Q-70 -98 -140 -74 L-140 56 Q-70 34 0 60 Z','#FFF8E6')+Pt('M0 -70 Q70 -98 140 -74 L140 56 Q70 34 0 60 Z','#FFFDF6')+[-40,-14,12].map(y=>Ln(`M-116 ${y-8} Q-70 ${y-22} -24 ${y-4}`,'#CBBFA6',5)).join('')+El(70,-20,34,30,'#F9C440')+Ln('M30 30 Q70 14 116 26','#6DA34D',7)+Ln('M0 -70 L0 60','#D9CBAE',5),
 copy:()=>Rc(-130,-84,260,168,8,'#FFFDF6')+[-54,-26,2,30,58].map(y=>Ln(`M-112 ${y} L112 ${y}`,'#C9DAF0',3)).join('')+`<text x="-96" y="-32" font-family="O" font-size="36" fill="#34457E">7 × 8 = ?</text><text x="-96" y="24" font-family="O" font-size="36" fill="#34457E">9 × 6 = 5</text>`+El(66,20,17,12,'#A9DBFF','opacity=".8"')+El(36,46,11,8,'#A9DBFF','opacity=".8"')+Ln('M40 -20 L104 -74','#F39A2B',12)+Ln('M40 -20 L32 -12','#333',7),
 phone:()=>Rc(-32,-58,64,116,12,'#1B2238')+Rc(-26,-48,52,94,6,'#9ED0FF'),
 basket:(t)=>[-60,-12,38].map((x,i)=>G(x,-52,.95,PROP.phone(),[-10,4,12][i])).join('')+Pt('M-130 -30 L130 -30 L104 76 L-104 76 Z','#C98F45')+[-6,20,46].map(y=>Ln(`M-122 ${y} L122 ${y}`,'#A87230',7)).join('')+Rc(-138,-42,276,24,12,'#DBA35A')+Rc(-94,2,188,46,8,'#FFF9E8')+`<text x="0" y="35" text-anchor="middle" font-family="D" font-weight="700" font-size="27" fill="#2B3F8A">फ़ोन का बिस्तर</text>`,
 camera:()=>PROP.phone(),
 album:()=>Rc(-190,-120,380,240,14,'#7A3E2C')+Rc(-178,-108,172,216,6,'#FFF6E0')+Rc(6,-108,172,216,6,'#FFF6E0')+[[-160,-92],[24,-92],[-160,8],[24,8]].map(([x,y],i)=>Rc(x,y,136,86,4,'#fff')+Rc(x+6,y+6,124,74,3,['#BFE0FF','#FFD98C','#CFE8C8','#F6C9B8'][i])+[0,1].map(j=>El(x+44+j*42,y+42,13,13,SK)+Rc(x+30+j*42,y+54,28,26,9,[['#4C74C4','#F6C445'],['#fff','#4C74C4'],['#F6C445','#E9705A'],['#4C74C4','#fff']][i][j])).join('')).join(''),
 gamla:()=>Pt('M-90 -20 L-20 -34 L-34 60 L-70 60 Z','#C4633C')+Pt('M20 -30 L88 -8 L62 62 L30 56 Z','#B25430')+Pt('M-70 60 Q0 20 74 62 Q0 82 -70 60 Z','#5A3B2A')+Ln('M-10 40 Q-30 -10 -78 -40 M-4 40 Q10 -20 58 -58 M-6 40 L-10 -40','#4F9A41',9)+[[-80,-42],[60,-62],[-10,-48]].map(([x,y])=>El(x,y,22,13,'#5FAE50')).join(''),
 matar:()=>El(0,20,120,40,'#8E9AB0')+El(0,12,116,36,steel)+[...Array(26)].map((_,i)=>El(-84+(i*37)%168,2+(i*13)%22,11,11,i%2?'#77BE55':'#5FA540')).join(''),
 soap:(t)=>Rc(-60,-24,120,48,20,'#F9A9B5')+[0,1,2,3,4,5,6].map(i=>`<circle cx="${-80+i*28+sn(t,.5,6,i*.2)}" cy="${-40-((t*46+i*37)%120)}" r="${10+(i%3)*7}" fill="#EAF6FF" fill-opacity=".75" stroke="#BFE0F5" stroke-width="3"/>`).join(''),
 veg:()=>Pt('M-140 0 L140 0 L112 84 L-112 84 Z','#C98F45')+Pt('M-110 0 Q-60 -90 -34 0 Z','#4F9A41')+Pt('M-40 4 L-6 -84 L22 4 Z','#E4572E')+Ln('M-6 -84 q-16 -24 -26 -22 M-6 -84 q8 -26 20 -26','#4F9A41',8)+El(56,-22,38,36,'#8E2C6B')+Ln('M56 -56 q-4 -30 14 -40','#4F9A41',8)+El(102,-8,26,24,'#F2C641')+Rc(-146,-8,292,22,11,'#DBA35A'),
 nashta:()=>El(0,16,150,44,'#8E9AB0')+El(0,8,146,40,steel)+El(-62,-4,30,20,'#fff')+El(-62,-4,13,10,'#F6B73C')+Ln('M-6 -24 Q34 26 84 -14','#F7D23E',24)+[0,1,2,3,4,5].map(i=>El(-24+i*13,20+(i%2)*7,8,7,'#C98F45')).join(''),
 cycle:(t,o)=>{const r=(o.spin||0)*t*300,w=(x)=>`<circle cx="${x}" cy="0" r="74" fill="none" stroke="#2A3150" stroke-width="13"/><g transform="translate(${x} 0) rotate(${r})">${[0,45,90,135].map(a=>`<path d="M-66 0 L66 0" stroke="#AEB8CC" stroke-width="3" transform="rotate(${a})"/>`).join('')}</g>`; return w(-130)+w(130)+Ln('M-130 0 L-46 -110 L84 -110 L130 0 M-46 -110 L0 0 L84 -110 M-130 0 L0 0','#E9584A',13)+Ln('M84 -110 L74 -164 L112 -172','#2A3150',11)+Ln('M-46 -110 L-54 -140','#2A3150',10)+Rc(-94,-156,80,18,9,'#2A3150')+El(0,0,16,16,YL);},
 toycar:()=>Rc(-70,-30,140,42,16,'#E9584A')+Pt('M-40 -30 Q-28 -66 4 -66 Q36 -66 44 -30 Z','#BFE0FF')+El(-38,14,19,19,INK)+El(38,14,19,19,INK),
 ludo:()=>Rc(-120,-60,240,120,8,'#fff')+Rc(-114,-54,92,46,4,'#E9584A')+Rc(22,-54,92,46,4,'#4F9A41')+Rc(-114,8,92,46,4,'#3D79C9')+Rc(22,8,92,46,4,'#F6C445'),
 mirror:()=>Rc(-130,-330,260,560,40,'#B98142')+Rc(-108,-308,216,516,28,'#CFE6F7')+Ln('M-70 -240 L10 -290 M-70 -180 L60 -262','#fff',9,'opacity=".7"'),
 mic:()=>Ln('M0 0 L0 330','#8E9AB0',12)+Rc(-22,-52,44,70,22,'#2A3150')+El(0,334,60,14,'#5A668A'),
 hearts:(t)=>[0,1,2].map(i=>{const u=((t*.35+i*.33)%1);return G(-50+i*50+sn(t,.5,10,i*.3),-u*150,.9+.3*(i%2),Pt('M0 20 C-34 -4 -26 -34 -10 -32 C-3 -31 0 -24 0 -20 C0 -24 3 -31 10 -32 C26 -34 34 -4 0 20 Z','#F0604D',`opacity="${(1-u)*.9}"`));}).join(''),
 roti:()=>El(0,0,84,26,'#E8B873')+El(-20,-3,12,5,'#C98F45')+El(26,4,10,4,'#C98F45')+Ln('M-120 -30 L120 -44','#B98142',22),
 clock:(t,o)=>`<circle r="66" fill="#FFFDF4" stroke="${YL}" stroke-width="11"/>`+Ln(`M0 0 L${Math.sin(o.h*Math.PI/6)*34} ${-Math.cos(o.h*Math.PI/6)*34}`,NV,9)+Ln('M0 0 L0 -48',NV,6)+El(0,0,7,7,'#E9584A'),
 zero:()=>''
};
// ---- sets. n: name
const light=(x,y,r,c,o)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="url(#${c})" opacity="${o}"/>`;
const win=(x,y,w,h,night)=>Rc(x-16,y-16,w+32,h+32,14,night?'#46578F':'#fff')+Rc(x,y,w,h,6,night?'url(#nsky)':'url(#dsky)')+(night?El(x+w*.7,y+h*.28,30,30,'#FFE9B0')+El(x+w*.7-13,y+h*.28-8,26,26,'#1a2550')+[[.2,.2],[.35,.5],[.15,.7],[.5,.15],[.85,.7]].map(([a,b])=>El(x+w*a,y+h*b,3.5,3.5,'#FFE9B0')).join(''):El(x+w*.25,y+h*.3,44,44,'#FFE28A')+El(x+w*.7,y+h*.35,60,20,'#fff'))+Rc(x+w/2-6,y,12,h,0,night?'#46578F':'#fff')+Rc(x,y+h/2-6,w,12,0,night?'#46578F':'#fff');
const lamp=(x,y,t)=>Ln(`M${x} -200 L${x} ${y}`,'#141d40',7)+Pt(`M${x-86} ${y+70} Q${x-70} ${y} ${x} ${y-6} Q${x+70} ${y} ${x+86} ${y+70} Z`,YL)+El(x,y+72,84,13,'#FFF1C2');
const frame=(x,y,w,h,c)=>Rc(x,y,w,h,8,'#C98F45')+Rc(x+12,y+12,w-24,h-24,4,'#FFF6E0')+El(x+w/2,y+h/2+4,w*.2,h*.2,c);
const plant=(x,y,s,t)=>G(x,y,s,Pt('M-50 -90 L50 -90 L36 0 L-36 0 Z','#C4633C')+[-60,-30,0,30,60].map((a,i)=>`<g transform="translate(0 -90) rotate(${a+sn(t,.2,2,i*.2)})">${Pt('M0 0 Q-26 -90 0 -170 Q26 -90 0 0 Z',i%2?'#4F9A41':'#3F8238')}</g>`).join(''));
const floor=(n)=>Rc(-600,1500,2300,700,0,n?'url(#nfl)':'url(#dfl)')+Rc(-600,1488,2300,20,0,n?'#141d40':'#E0B878');
const SET={
 kitchen:(t,n)=>Rc(-600,-300,2300,1850,0,n?'url(#nwall)':'url(#dwall)')+[...Array(5)].map((_,r)=>[...Array(15)].map((_,c)=>Rc(-560+c*150,820+r*78,142,70,6,n?(r+c)%3?'#33447B':'#3A4C86':(r+c)%3?'#FFF6E2':'#FBEBC9')).join('')).join('')+Rc(-600,360,760,300,14,n?'#1B2850':NV2)+Rc(-380,380,240,260,10,n?'#22315F':'#354A89')+Rc(-120,380,240,260,10,n?'#22315F':'#354A89')+El(-160,520,7,20,YL)+El(-100,520,7,20,YL)+win(330,380,330,330,n)+Rc(780,360,900,24,8,n?'#6B5030':'#C98F45')+[830,930,1030].map((x,i)=>Rc(x-38,250+i*8,76,110-i*8,12,steel)+Rc(x-42,240+i*8,84,18,8,'#9AA6BC')).join('')+Rc(-600,1190,2300,40,8,n?'#8A6A3E':'#D9A95F')+Rc(-600,1230,2300,270,0,n?'#1B2850':NV2)+[...Array(9)].map((_,c)=>Rc(-560+c*250,1250,230,235,10,n?'#22315F':'#354A89')+El(-560+c*250+200,1365,6,20,YL)).join('')+floor(n)+(n?lamp(840,520,t):''),
 living:(t,n)=>Rc(-600,-300,2300,1850,0,n?'url(#nwall)':'url(#dwall)')+win(90,420,300,360,n)+Pt('M50 390 Q90 700 40 1100 L-40 1100 L-40 390 Z',n?'#A8752A':'#F6C96A')+Pt('M430 390 Q400 700 440 1100 L520 1100 L520 390 Z',n?'#A8752A':'#F6C96A')+Rc(-60,372,600,22,11,'#8A5A2B')+frame(640,470,150,190,'#4C8FD0')+frame(820,520,190,140,'#F6B73C')+Rc(170,1070,780,250,60,n?'#2F4A86':'#4C74C4')+Rc(120,1190,880,230,50,n?'#26407A':'#3F66B4')+Rc(90,1140,110,290,46,n?'#34508F':'#557DCC')+Rc(920,1140,110,290,46,n?'#34508F':'#557DCC')+Rc(240,1120,140,130,26,YL,'transform="rotate(-8 310 1180)"')+floor(n)+El(540,1610,620,70,n?'#5B3F5E':'#E9A08A','opacity=".55"')+El(540,1610,520,54,n?'#76507A':'#F4BCA6','opacity=".6"')+plant(-10,1520,1.25,t)+(n?lamp(860,360,t):''),
 bedroom:(t,n)=>Rc(-600,-300,2300,1850,0,n?'url(#nwall)':'url(#dwall)')+win(620,400,330,330,n)+[...Array(7)].map((_,i)=>El(80+i*82,470+Math.sin(i*1.05)*34,10,10,n?'#FFD777':'#F2A19A')+Ln(i<6?`M${80+i*82} ${470+Math.sin(i*1.05)*34} L${162+i*82} ${470+Math.sin((i+1)*1.05)*34}`:'M0 0','#B9A57A',3)).join('')+frame(130,600,170,200,'#6DA34D')+Rc(-140,1010,90,520,20,'#8A5A2B')+Rc(-90,1230,1260,200,30,n?'#C9D3EC':'#fff')+Rc(-90,1300,1260,200,24,n?'#3A5296':'#6E94DA')+[...Array(8)].map((_,i)=>El(20+i*150,1390,15,15,YL,'opacity=".75"')).join('')+Rc(-60,1150,300,130,50,n?'#E6ECFA':'#FFF6E0')+floor(n)+(n?G(1010,1130,1,Rc(-14,0,28,120,8,'#8A5A2B')+Pt('M-74 0 L-46 -96 L46 -96 L74 0 Z',YL)):''),
 park:(t,n)=>Rc(-600,-300,2300,1900,0,n?'url(#eve)':'url(#dsky)')+El(850,420,90,90,n?'#FFB65C':'#FFE28A')+[[180,430,1],[620,330,.7],[1040,600,.8]].map(([x,y,s],i)=>G(x+((t*9+i*50)%120),y,s,El(0,0,110,34,'#fff','opacity=".85"')+El(-40,-22,54,34,'#fff','opacity=".85"')+El(34,-30,60,42,'#fff','opacity=".85"'))).join('')+Pt('M-600 1150 Q-100 900 420 1120 T1700 1060 L1700 1600 L-600 1600 Z',n?'#5E8A5A':'#A9D68C')+Pt('M-600 1260 Q200 1080 900 1250 T1700 1230 L1700 1600 L-600 1600 Z',n?'#4B7A4C':'#86C26E')+[[40,1290,1.2],[980,1270,1.35]].map(([x,y,s],i)=>G(x,y,s,Rc(-22,-230,44,240,12,'#8A5A2B')+G(0,-290,1,El(0,0,150,130,n?'#3F7A45':'#5FAE50')+El(-90,46,90,76,n?'#3F7A45':'#5FAE50')+El(92,42,96,80,n?'#4C8A50':'#6DBB5C'),sn(t,.15,1.4,i*.4)))).join('')+Rc(-600,1430,2300,800,0,n?'#7E9B5C':'#9FD07A')+Pt('M-600 1540 Q540 1450 1700 1540 L1700 1720 Q540 1650 -600 1720 Z','#E9CFA0'),
 school:(t,n)=>Rc(-600,-300,2300,1900,0,'url(#dsky)')+Rc(60,560,960,900,10,'#F7D48B')+Rc(30,520,1020,66,10,'#C4633C')+Rc(330,410,420,110,14,NV2)+`<text x="540" y="484" text-anchor="middle" font-family="D" font-weight="700" font-size="62" fill="#fff">स्कूल</text>`+[0,1,2,3].map(i=>Rc(120+i*228,680,150,170,10,'#fff')+Rc(132+i*228,692,126,146,6,'#9CC9EC')).join('')+Rc(410,1010,260,450,14,'#8A5A2B')+Rc(426,1026,108,434,6,'#A8713A')+Rc(546,1026,108,434,6,'#A8713A')+Rc(-600,1450,2300,700,0,'#E9CFA0')+[-20,1080].map(x=>plant(x,1500,1.4,t)).join(''),
 stage:(t,n)=>Rc(-600,-300,2300,1900,0,'#121b3d')+Pt('M200 -200 L880 -200 L1000 1500 L80 1500 Z','url(#spot)','opacity=".6"')+Pt('M-600 -200 L170 -200 Q240 700 60 1480 L-600 1480 Z','#A5243D')+Pt('M1700 -200 L910 -200 Q840 700 1020 1480 L1700 1480 Z','#A5243D')+[-60,40,130,950,1040,1130].map(x=>Ln(`M${x} -200 Q${x+(x<500?26:-26)} 700 ${x-(x<500?30:-30)} 1470`,'#7E1830',12)).join('')+Rc(-600,1470,2300,800,0,'#8A5A2B')+Rc(-600,1470,2300,22,0,'#C98F45')+[...Array(9)].map((_,i)=>El(-20+i*140,1500,17,17,'#FFE9B0')).join(''),
 hall:(t,n)=>Rc(-600,-300,2300,2300,0,'#18224a')+Pt('M420 -200 L700 -200 L960 1500 L160 1500 Z','url(#spot)','opacity=".55"')+[0,1,2].map(r=>[...Array(8)].map((_,i)=>El(-60+i*172+(r%2)*80,1330+r*150,62,66,['#26335f','#202c56','#1a2549'][r])+Rc(-140+i*172+(r%2)*80,1390+r*150,160,260,50,['#26335f','#202c56','#1a2549'][r])).join('')).join(''),
 market:(t,n)=>Rc(-600,-300,2300,1900,0,'url(#dsky)')+[0,1,2,3,4,5,6,7].map(i=>Pt(`M${-90+i*160} 520 L${70+i*160} 520 L${70+i*160} 660 Q${-10+i*160} 720 ${-90+i*160} 660 Z`,i%2?'#fff':YL)).join('')+Rc(-90,500,1280,30,10,'#8A5A2B')+[-60,1120].map(x=>Rc(x,520,26,960,8,'#8A5A2B')).join('')+Rc(-60,1090,1210,60,10,'#C98F45')+Rc(-60,1150,1210,330,0,'#A8713A')+['#E4572E','#4F9A41','#8E2C6B','#F2C641','#E9584A','#77BE55'].map((c,i)=>[...Array(7)].map((_,j)=>El(20+i*190+(j%4)*38-(j>3?-18:0),1078-(j>3?34:0),25,23,c)).join('')).join('')+Rc(-600,1470,2300,700,0,'#E9CFA0'),
 table:(t,n)=>Rc(-600,-300,2300,2600,0,n?'url(#nwall)':'url(#dwall)')+[...Array(6)].map((_,i)=>El(120+i*190,520+(i*137)%260,50+(i*31)%50,50+(i*31)%50,n?'#FFD777':'#fff',`opacity="${n?.10:.4}"`)).join('')+Rc(-600,1010,2300,1200,0,n?'#6B4A2C':'#D9A95F')+[1080,1210,1380,1580].map(y=>Ln(`M-600 ${y} Q540 ${y+22} 1700 ${y-8}`,n?'#5A3D24':'#C99448',7,'opacity=".7"')).join('')+El(540,1330,430,90,'#0B1230','opacity=".18"'),
 rain:(t,n)=>SET.park(t,1)+Rc(-600,-300,2300,2300,0,'#2C3F78','opacity=".35"')+[...Array(46)].map((_,i)=>{const x=(i*97)%1200-60,y=((i*173+t*1300)%2000)-60;return Ln(`M${x} ${y} l-12 54`,'#CFE6FF',5,'opacity=".6"');}).join('')
};
const DEFS=`<defs><radialGradient id="skin" cx=".42" cy=".4" r=".75"><stop offset="0" stop-color="#DBA275"/><stop offset="1" stop-color="#C08257"/></radialGradient>
<linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#AAB5C7"/><stop offset=".35" stop-color="#F4F7FB"/><stop offset=".7" stop-color="#C6CFDD"/><stop offset="1" stop-color="#9BA7BC"/></linearGradient>
<linearGradient id="nwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A2650"/><stop offset="1" stop-color="#3A4C86"/></linearGradient><linearGradient id="dwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9BC"/><stop offset="1" stop-color="#FFF5DE"/></linearGradient>
<linearGradient id="nfl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A4258"/><stop offset="1" stop-color="#2A2444"/></linearGradient><linearGradient id="dfl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0CB8D"/><stop offset="1" stop-color="#DDA964"/></linearGradient>
<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F1838"/><stop offset="1" stop-color="#2D3F7A"/></linearGradient><linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CC8F2"/><stop offset="1" stop-color="#FFF0CC"/></linearGradient><linearGradient id="eve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#33467F"/><stop offset=".6" stop-color="#F2A65A"/><stop offset="1" stop-color="#FFD28A"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#FFD27A" stop-opacity=".75"/><stop offset=".5" stop-color="#FFB94E" stop-opacity=".25"/><stop offset="1" stop-color="#FFB94E" stop-opacity="0"/></radialGradient><linearGradient id="spot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".75"/><stop offset="1" stop-color="#FFE9B0" stop-opacity=".25"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".55" r=".75"><stop offset=".55" stop-color="#0B1230" stop-opacity="0"/><stop offset="1" stop-color="#0B1230" stop-opacity=".55"/></radialGradient></defs>`;

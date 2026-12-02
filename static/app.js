"use strict";
/* Mente em Foco: camada de interface (HTML + CSS + JS).
   Toda a regra de negócio fica em Python: anonimato, moderação, alerta de risco,
   respostas dos ouvintes, cálculo da reflexão e apagamento (ver app.py).
   O navegador só desenha a tela e usa recursos que só existem nele: voz e animação. */
const $=s=>document.querySelector(s);
const CFG=window.CONFIG;
const CH=CFG.personagens.map(p=>({n:p.nome,img:"/static/"+p.img,c:p.cor,t:p.descricao,p:p.tom,r:p.velocidade}));
const Q=CFG.perguntas.map(d=>({k:d.chave,t:d.titulo,c:d.cor,i:d.intro,q:d.itens,sens:d.sensivel}));
const OPTS=CFG.opcoes,SKIP=CFG.pular;
const BR=CFG.respiracao.map(b=>({i:b.inicio,c:b.conclusao}));
const S={ctx:null,ch:0,role:"estudante",id:"",voice:true,busy:false,on:false};
const DI=null;
async function api(rota,corpo){const r=await fetch("/api/"+rota,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(corpo||{})});return r.json()}
function mem(n){$("#mem").textContent=`Na memória agora: ${n} mensagem${n==1?"":"s"}`}
function add(w,t){const d=document.createElement("div");d.className="b "+w;d.textContent=t;$("#log").append(d);$("#log").scrollTop=1e5}
function sys(t){const d=document.createElement("div");d.className="sys";d.textContent=t;$("#log").append(d);$("#log").scrollTop=1e5}


// elenco
document.querySelectorAll(".pick").forEach((b,i)=>{b.onclick=()=>{S.ch=i;document.querySelectorAll(".pick").forEach((x,j)=>x.setAttribute("aria-pressed",j===i))}});

function say(t){if(!S.voice||!("speechSynthesis"in window))return;speechSynthesis.cancel();const c=CH[S.ch],u=new SpeechSynthesisUtterance(t.replace(/\b[kK]{3,}\b/g,"ha ha ha"));u.lang="pt-BR";
 const v=speechSynthesis.getVoices().find(v=>/pt[-_]BR/i.test(v.lang));if(v)u.voice=v;u.pitch=c.p;u.rate=c.r;
 u.onstart=()=>$("#stage").classList.add("speaking");u.onend=u.onerror=()=>$("#stage").classList.remove("speaking");speechSynthesis.speak(u)}


// fluxo
document.querySelectorAll("[data-role]").forEach(b=>b.onclick=()=>start(b.dataset.role));
async function start(role){S.role=role;S.on=false;S.id="";const c=CH[S.ch];
 $("#sala").hidden=false;$("#live").hidden=true;$("#fim").hidden=true;$("#fila").hidden=false;$("#risk").hidden=true;$("#log").textContent="";
 $("#idl").textContent="";mem(0);
 $("#filat").textContent=role==="estudante"?"Procurando um ouvinte para você…":"Procurando um estudante que precisa de apoio…";
 $("#sala").scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"});
 speechSynthesis&&speechSynthesis.getVoices();
 let r;try{r=await api("iniciar",{papel:role,personagem:S.ch,ctx:S.ctx})}catch(e){$("#filat").textContent="Sem conexão com o servidor. Tente de novo.";return}
 S.id=r.id;$("#idl").textContent=`ID temporário: ${S.id} · ${role==="estudante"?"Estudante":"Ouvinte"}`;
 setTimeout(()=>{if(S.id!==r.id)return;$("#fila").hidden=true;$("#live").hidden=false;$("#stage").style.setProperty("--c",c.c);$("#simg").src=c.img;$("#who").textContent=c.n;S.on=true;
  if(r.risco_inicial)$("#risk").hidden=false;add("bot",r.abertura);mem(r.total);say(r.abertura);$("#inp").focus()},1800)}

async function send(raw){const t=raw.trim();if(!t||S.busy||!S.on)return;S.busy=true;
 try{
  const r=await api("enviar",{id:S.id,texto:t});
  if(r.erro){sys("A sessão expirou. Comece uma nova conversa.");return}
  if(r.bloqueada){sys(r.aviso);return}
  $("#inp").value="";add("me",t);mem(r.total);
  if(r.risco){$("#risk").hidden=false;add("bot",r.resposta);say(r.resposta);return}
  const d=document.createElement("div");d.className="b bot";d.textContent="…";$("#log").append(d);
  let x;try{x=await api("responder",{id:S.id})}catch(e){x=null}
  d.remove();
  if(x&&x.resposta){add("bot",x.resposta);mem(x.total);say(x.resposta)}else sys("Não consegui responder agora. Tente de novo.");
 }catch(e){sys("Sem conexão com o servidor.")}finally{S.busy=false}}
$("#send").onclick=()=>send($("#inp").value);
$("#inp").onkeydown=e=>{if(e.key==="Enter")send($("#inp").value)};

// voz de entrada
let SR=window.SpeechRecognition||window.webkitSpeechRecognition,rec=null,on=false;
function setMic(v){on=v;$("#mic").setAttribute("aria-pressed",v)}
function initMic(){if(!DI&&!SR)return;$("#mic").hidden=false;
 if(DI){DI.onPartial(({text})=>{$("#inp").value=text});DI.onFinal(({text})=>{$("#inp").value=text;send(text)});DI.onState(({state})=>setMic(state==="listening"))}}
$("#mic").onclick=()=>{speechSynthesis&&speechSynthesis.cancel();
 if(on){DI?DI.stop():rec&&rec.stop();return}
 if(DI){DI.start().catch(()=>{});return}
 rec=new SR();rec.lang="pt-BR";rec.interimResults=true;
 rec.onresult=e=>{const t=[...e.results].map(r=>r[0].transcript).join("");$("#inp").value=t;if(e.results[e.results.length-1].isFinal)send(t)};
 rec.onend=()=>setMic(false);rec.onerror=()=>setMic(false);rec.start();setMic(true)};
$("#vz").onclick=()=>{S.voice=!S.voice;$("#vz").setAttribute("aria-pressed",S.voice);$("#vz").textContent="Voz alta: "+(S.voice?"ligada":"desligada");if(!S.voice)speechSynthesis.cancel()};


// encerramento: o servidor apaga a conversa
$("#end").onclick=async()=>{speechSynthesis&&speechSynthesis.cancel();if(rec)rec.stop();if(DI&&on)DI.stop();
 const id=S.id;S.id="";S.on=false;S.ctx=null;$("#log").textContent="";$("#inp").value="";mem(0);$("#idl").textContent="ID temporário apagado";
 $("#live").hidden=true;$("#fim").hidden=false;$("#obg").textContent="";$("#novo").hidden=true;rated=0;paint(0);
 if(id)try{await api("encerrar",{id})}catch(e){}};
addEventListener("pagehide",()=>{if(S.id)navigator.sendBeacon("/api/encerrar",new Blob([JSON.stringify({id:S.id})],{type:"application/json"}))});

let rated=0;
function paint(n){document.querySelectorAll(".star").forEach((s,i)=>{s.textContent=i<n?"★":"☆"})}
(function(){const w=$("#stars");for(let i=1;i<=5;i++){const b=document.createElement("button");b.className="star";b.textContent="☆";b.setAttribute("aria-label",i+(i==1?" estrela":" estrelas"));
 b.onmouseenter=()=>{if(!rated)paint(i)};b.onmouseleave=()=>{if(!rated)paint(0)};
 b.onclick=()=>{rated=i;paint(i);api("avaliar",{nota:i});$("#obg").textContent=`Obrigado! Você deu ${i} de 5. A avaliação é anônima: sem nome e sem ID.`;$("#novo").hidden=false};w.append(b)}})();
$("#novo").onclick=()=>{$("#sala").hidden=true;scrollTo({top:0})};
// espaço de reflexão
let A={},st=-1,R=null;
function show(n){st=n;$("#rin").hidden=n!==-1;$("#rstep").hidden=n<0||n>=Q.length;$("#res").hidden=n!==Q.length;if(n>=0&&n<Q.length)draw();scrollTo({top:0})}
function draw(){const d=Q[st],box=$("#dom");box.textContent="";box.style.setProperty("--c",d.c);
 $("#prog").textContent=`Parte ${st+1} de ${Q.length}`;
 const h=document.createElement("h3"),p=document.createElement("p");h.textContent=d.t;p.className="lead";p.textContent=d.i;box.append(h,p);
 A[d.k]=A[d.k]||[];const opts=d.sens?[...OPTS,SKIP]:OPTS;
 d.q.forEach((q,qi)=>{const f=document.createElement("fieldset"),l=document.createElement("legend"),o=document.createElement("div");l.textContent=q;o.className="opts";
  opts.forEach((x,v)=>{const val=v===4?"x":String(v),lb=document.createElement("label"),r=document.createElement("input"),sp=document.createElement("span");
   r.type="radio";r.name=`q${st}_${qi}`;r.value=val;r.checked=A[d.k][qi]===val;r.onchange=()=>{A[d.k][qi]=val};sp.textContent=x;lb.append(r,sp);o.append(lb)});
  f.append(l,o);box.append(f)});
 $("#rnext").textContent=st===Q.length-1?"Ver minha sugestão":"Continuar"}

async function result(){const box=$("#rsug");box.textContent="";
 R=await api("reflexao",{respostas:A});
 $("#rsafe").hidden=!R.seguranca;$("#rskip").hidden=!R.pulou;$("#hp").textContent=R.ajuda;$("#rlead").textContent=R.abertura;
 R.sugestoes.forEach(s=>{const sec=document.createElement("div"),h=document.createElement("h3"),p=document.createElement("p"),ul=document.createElement("ul");
  sec.className="sug";sec.style.setProperty("--c",s.cor);h.textContent=s.titulo;p.textContent=s.texto;s.acoes.forEach(t=>{const li=document.createElement("li");li.textContent=t;ul.append(li)});sec.append(h,p,ul);box.append(sec)});
 if(R.fortes){const p=document.createElement("p");p.className="note";p.textContent=R.fortes;box.append(p)}
 show(Q.length)}
$("#rgo").onclick=()=>show(0);
$("#rback").onclick=()=>show(st-1);
$("#rnext").onclick=()=>st===Q.length-1?result():show(st+1);
$("#clr").onclick=()=>{A={};R=null;S.ctx=null;show(-1)};
// levar temas para a conversa (só temas, nunca respostas)
$("#toChat").onclick=()=>{S.ctx=R&&$("#shr").checked&&(R.areas.length||R.seguranca)?{areas:R.areas,nivel:R.nivel,seguranca:R.seguranca}:null;tab(1);start("estudante")};
// respirar agora

const B={t:[],iv:0,run:false,voice:true,again:false,N:6},RM=matchMedia("(prefers-reduced-motion:reduce)").matches;
function bsay(t,cb){let done=false;let cur=null;const go=()=>{if(!cur||B.sp===cur)$("#bpanel").classList.remove("speaking");if(!done){done=true;cb&&cb()}};
 if(!B.voice||!("speechSynthesis"in window)){cb&&B.t.push(setTimeout(go,900));return}
 speechSynthesis.cancel();const c=CH[S.ch],u=new SpeechSynthesisUtterance(t);u.lang="pt-BR";const v=speechSynthesis.getVoices().find(v=>/pt[-_]BR/i.test(v.lang));if(v)u.voice=v;u.pitch=c.p;u.rate=Math.min(c.r,1)*.9;
 cur=B.sp=u;u.onstart=()=>$("#bpanel").classList.add("speaking");u.onend=u.onerror=go;if(cb)B.t.push(setTimeout(go,15000));speechSynthesis.speak(u)}
function bstop(){B.sp=null;$("#bpanel").classList.remove("speaking");B.run=false;B.t.forEach(clearTimeout);B.t=[];clearInterval(B.iv);B.iv=0;speechSynthesis&&speechSynthesis.cancel()}
function bdots(n,all){const w=$("#bdots");if(!w.children.length)for(let i=0;i<B.N;i++)w.append(document.createElement("i"));
 [...w.children].forEach((d,i)=>{d.className=all||i<n?"on":i===n?"now":""})}
function bnum(sec){clearInterval(B.iv);const el=$("#bnum");el.textContent=sec||"";if(!sec)return;let s=sec;
 B.iv=setInterval(()=>{s--;el.textContent=s>0?s:"";if(s<=0)clearInterval(B.iv)},1000)}
function bph(txt,sc,ms,ph,cnt){const c=$("#bc");c.style.transition=RM?"none":`transform ${ms}ms ease-in-out,box-shadow 1s`;void c.offsetWidth;
 c.style.transform=RM?"scale(.85)":`scale(${sc})`;$("#bstage").dataset.ph=ph||"";$("#bt").textContent=txt;bnum(cnt?Math.round(ms/1000):0)}
function bctl(running){$("#bgo").hidden=running;$("#bstopb").hidden=!running}
function bcyc(n){if(!B.run)return;
 if(n>=B.N){bph("Respire do seu jeito",.8,1500,"");bdots(0,true);$("#bn").textContent="Você fez as "+B.N+" respirações";
  $("#bgo").textContent="Mais um minuto";B.again=true;B.run=false;bctl(false);$("#bafter").hidden=false;bsay(BR[S.ch].c);return}
 $("#bn").textContent=`Respiração ${n+1} de ${B.N}`;bdots(n);
 bph("Puxe o ar pelo nariz",1,4000,"in",true);if(n<2)bsay("Puxa o ar devagar");
 B.t.push(setTimeout(()=>{if(!B.run)return;bph("Solte devagar",.62,6000,"out",true);if(n<2)bsay("Solta, bem devagar");B.t.push(setTimeout(()=>bcyc(n+1),6000))},4000))}
function setB(){const c=CH[S.ch];bstop();B.again=false;$("#bimg").src=c.img;$("#bpanel").style.setProperty("--c",c.c);
 const e=$("#bc");e.style.transition="none";e.style.transform="scale(.62)";$("#bstage").dataset.ph="";bnum(0);bdots(-1);
 $("#blead").textContent=`Uma pausa de um minuto, com a voz de ${c.n}. Respire junto com o círculo, sem forçar.`;
 $("#bt").textContent="Quando quiser, comece.";$("#bn").textContent=`${B.N} respirações · cerca de 1 minuto`;
 $("#bgo").textContent="Começar";bctl(false);$("#bafter").hidden=true;$("#bvz").textContent="Voz: "+(B.voice?"ligada":"desligada")}
$("#bgo").onclick=()=>{bstop();B.run=true;bctl(true);$("#bafter").hidden=true;
 if(B.again){bcyc(0);return}
 $("#bt").textContent="Vamos começar";$("#bn").textContent="Ajeite-se e solte os ombros";bsay(BR[S.ch].i,()=>bcyc(0))};
$("#bstopb").onclick=setB;
$("#bafterChat").onclick=()=>tab(1);$("#bafterRef").onclick=()=>tab(2);
$("#bvz").onclick=()=>{B.voice=!B.voice;$("#bvz").setAttribute("aria-pressed",B.voice);$("#bvz").textContent="Voz: "+(B.voice?"ligada":"desligada");if(!B.voice)speechSynthesis&&speechSynthesis.cancel()};
["#brC","#rbr1","#rbr2"].forEach(x=>$(x).onclick=()=>tab(3));
// abas
const HS={2:"#reflexao",3:"#respirar"};
function tab(n){[1,2,3].forEach(i=>{$("#v"+i).hidden=n!==i;$("#t"+i).setAttribute("aria-current",n===i?"page":"false")});
 speechSynthesis&&speechSynthesis.cancel();bstop();if(n===3)setB();
 try{history.replaceState(null,"",HS[n]||location.pathname+location.search)}catch(e){}scrollTo({top:0})}
$("#t1").onclick=()=>tab(1);$("#t2").onclick=()=>tab(2);$("#t3").onclick=()=>tab(3);
const fromHash=()=>tab(location.hash==="#reflexao"?2:location.hash==="#respirar"?3:1);
if(location.hash)fromHash();
addEventListener("hashchange",fromHash);
initMic();

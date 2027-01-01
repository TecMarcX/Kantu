// Cada columna de la distribución remite a un grupo disjunto de materias.
// Los grupos sin equivalencia permanecen visibles en el cuadro informativo.
function distribucionElegida(r){
 if(r.zone!=='A'||r.subject||r.ids||!r.track)return null;
 const pauta=db.get(r.univ)?.distribution;
 const perfil=pauta?.tracks.find(t=>t.name===r.track);
 if(!perfil)return null;
 return pauta.groups.map((g,i)=>({...g,n:perfil.counts[i]})).filter(g=>g.n&&g.subjects.length);
}
function selectorDeArea(d,actual,cambiar){
 const opciones=d.distribution.tracks.map(t=>[t.name,t.name]);
 return selector('Área o modalidad',[['','Sin elegir área'],...opciones],actual||'',cambiar,'admision-area');
}
function cuadroDeAdmision(d){
 const p=d.distribution;
 if(!p)return '';
 const t=p.tracks.find(t=>t.name===vistaActual.track)||p.tracks[0];
 const n=t.counts.reduce((a,b)=>a+b,0);
 const disponibles=distribucionElegida({zone:'A',univ:d.id,track:t.name}).reduce((a,b)=>a+b.n,0);
 return `${encabezado('Distribución de preguntas',crearEtiqueta(contar(n,'pregunta')))}
 ${p.tracks.length>1?selector('Área o modalidad',p.tracks.map(t=>[t.name,t.name]),t.name,v=>{vistaActual.track=v;actualizarVista()},'admision-area'):`<p><b>${escapar(t.name)}</b></p>`}
 <dl class="admision-conteos">${p.groups.map((g,i)=>t.counts[i]?`<div><dt>${escapar(g.label)}</dt><dd>${t.counts[i]}</dd></div>`:'').join('')}</dl>
 <p class="fine">${escapar(p.note)}</p>
 ${crearBoton(crearIcono('target',19)+'Practicar esta distribución ('+disponibles+')',()=>{
    S.univ=d.id;guardarProgreso();
    configurarPrueba('A',{univ:d.id,track:t.name,size:disponibles,mins:Math.ceil(disponibles*1.5)});
 },'outline wide')}
 <div class="lines">${enlaceExterno(p.source,p.url,'Ver cuadro original en línea')}</div>`;
}
function muestraPorArea(banco,n,grupos,adaptativo=false,aleatorio=Math.random){
 const lotes=grupos.map(g=>({
   peso:g.n,banco:banco.filter(q=>g.subjects.includes(q.subject)),cantidad:0
 }));
 const total=lotes.reduce((s,l)=>s+l.peso,0);
 // Asigna el siguiente cupo al grupo más rezagado respecto de su cuota.
 // Si la dificultad agota un grupo, se usan otros de la misma área.
 for(let i=1;i<=n;i++){
  let mejor=null,deficit=-Infinity;
  for(const l of lotes){
   if(l.cantidad>=l.banco.length)continue;
   const falta=i*l.peso-l.cantidad*total;
   if(falta>deficit){mejor=l;deficit=falta}
  }
  if(!mejor)break;
  mejor.cantidad++;
 }
 const ids=[];
 for(const l of lotes)if(l.cantidad)ids.push(...elegirMuestra(l.banco,l.cantidad,null,adaptativo,aleatorio));
 return mezclar(ids,aleatorio);
}

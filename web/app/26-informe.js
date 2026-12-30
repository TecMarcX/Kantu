
// El informe escolar se calcula en el dispositivo. Una pregunta cuenta una
// sola vez aunque se haya intentado varias veces. Solo se ve su último estado.
function resumenDelGrado(grado){
 const completados=new Set(S.done),filas=[],porRevisar=[],paraRecordar=[],logros=[];
 let vistos=0,temas=0,banco=0,respondidas=0,propias=0,pistas=0,pendientes=0;
 for(const materia of clasesDelGrado(grado)){
   const fichas=temasDelCurso('C',grado,materia);
   const fila={materia,temas:fichas.length,vistos:0,banco:0,respondidas:0,propias:0,pistas:0,pendientes:0,vencidas:0};
   let ejemplo=null;
   for(const ficha of fichas){
     if(completados.has(ficha.id))fila.vistos++;
     fila.banco+=ficha.testIds.length;
     let correctas=0,problemas=[],vencidas=[],conPista=0,cuando=0;
     for(const id of ficha.testIds){
       const dato=S.logs[id];
       if(!dato||!dato.tried)continue;
       cuando=Math.max(cuando,dato.when||0);
       fila.respondidas++;
       if(!dato.last){fila.pendientes++;problemas.push(id)}
       else if(dato.assist){fila.pistas++;conPista++;problemas.push(id)}
       else{
         fila.propias++;correctas++;
         if(pendientesRepaso(dato)<=indiceDia()){fila.vencidas++;vencidas.push(id)}
       }
     }
     const muestra={id:ficha.id,titulo:materia==='Inglés'?'Práctica del curso de Inglés':ficha.title,materia,cuando};
     if(problemas.length){
       const caso={...muestra,ids:problemas,conPista};
       porRevisar.push(caso);
       if(!ejemplo||caso.ids.length>ejemplo.ids.length)ejemplo=caso;
     }else if(vencidas.length)paraRecordar.push({...muestra,ids:vencidas});
     else if(correctas&&correctas===ficha.testIds.length)logros.push(muestra);
   }
   fila.ejemplo=ejemplo;
   filas.push(fila);
   vistos+=fila.vistos;temas+=fila.temas;banco+=fila.banco;respondidas+=fila.respondidas;
   propias+=fila.propias;pistas+=fila.pistas;pendientes+=fila.pendientes;
 }
 // Una primera sugerencia por curso evita que un solo curso eclipse a los demás.
 const criterio=(a,b)=>b.ids.length-a.ids.length||a.cuando-b.cuando;
 const opciones=[...porRevisar.sort(criterio),...paraRecordar.sort(criterio)],sugerencias=[],usadas=new Set();
 for(const tema of opciones){
   if(!usadas.has(tema.materia)){sugerencias.push(tema);usadas.add(tema.materia)}
   if(sugerencias.length===3)break;
 }
 for(const tema of opciones){
   if(sugerencias.length===3)break;
   if(!sugerencias.includes(tema))sugerencias.push(tema);
 }
 const fecha=diaLocal().split('-').reverse().join('/');
 return {grado,fecha,vistos,temas,banco,respondidas,propias,pistas,pendientes,filas,sugerencias,logros:logros.sort((a,b)=>b.cuando-a.cuando)};
}
function motivoDeRepaso(tema){
 if(tema.conPista===undefined)return 'Volver a practicar';
 if(tema.conPista===tema.ids.length)return 'Probar sin pista';
 return 'Revisar la solución';
}
function practicarInforme(grado,materia=''){
 const lista=diagnostico('C',grado,materia);
 iniciarPrueba(lista,'Diagnóstico · '+(materia||nombreGrado(grado)),'C','exam',0);
}
function vistaInforme(){
 const g=vistaActual.grade||S.grade,r=resumenDelGrado(g);
 const orden=grupoFiltros([['todo','Todos'],['repasar','Por reforzar'],['nuevo','Sin práctica']],vistaActual.filtro||'todo',v=>{vistaActual.filtro=v;actualizarVista()},'informe-filtros');
 const visibles=r.filas.filter(f=>vistaActual.filtro==='repasar'?f.pistas+f.pendientes+f.vencidas>0:vistaActual.filtro==='nuevo'?!f.respondidas:true);
 const enfoque=r.sugerencias.map(t=>filaConEnlace(t.titulo,t.materia+' · '+motivoDeRepaso(t),'target',()=>{
  iniciarPrueba(t.ids,t.titulo,'C');
 })).join('');
 const logro=r.logros[0];
 const inicio=()=>practicarInforme(g);
 return {bar:barraInterior('Informe por grado'),body:`
  ${selector('Grado',gradosDisponibles.map(n=>[n,nombreGrado(n)]),g,v=>{vistaActual.grade=Number(v);vistaActual.filtro='todo';actualizarVista(0)},'grado-informe')}
  <section class="resumen-informe">
    <div class="line"><b>Práctica acumulada</b><small>${r.fecha}</small></div>
    <h2>${r.respondidas?contar(r.respondidas,'pregunta distinta','preguntas distintas'):'Tu primera práctica'}</h2>
    <p>${r.respondidas?'Se toma la última respuesta a cada pregunta.':'Empieza con un diagnóstico para saber qué temas repasar.'}</p>
    ${r.respondidas?`<div class="medida-informe" aria-hidden="true"><span style="width:${100*r.propias/r.respondidas}%"></span><span style="width:${100*r.pistas/r.respondidas}%"></span><span style="width:${100*r.pendientes/r.respondidas}%"></span></div>
    <div class="cuentas-informe"><span><b>${r.propias}</b>Bien sin pista</span><span><b>${r.pistas}</b>Bien con pista</span><span><b>${r.pendientes}</b>Por corregir</span></div>`:crearBoton('Iniciar diagnóstico',inicio,'solid wide')}
  </section>
  <p class="fine">${r.vistos} de ${r.temas} temas marcados como estudiados. El informe incluye los cursos activos del grado y se prepara en este dispositivo.</p>
  ${crearBoton(crearIcono('file-down',20)+'Guardar informe en PDF',()=>guardarInforme(r),'outline wide','id="guardar-informe"')}
  ${enfoque?encabezado('Qué repasar primero')+'<div class="lines">'+enfoque+'</div>':''}
  ${logro?`<div class="logro-informe">${crearIcono('book-open-check',23)}<div><b>Una práctica resuelta sin pistas</b><p>${escapar(logro.titulo)} · ${escapar(logro.materia)}</p></div></div>`:''}
  ${encabezado('Resultados por curso')}
  ${orden}
  <div class="filas-informe">
  ${visibles.length?visibles.map(f=>{
    const numero=f.pendientes+f.pistas+f.vencidas;
    const repasar=()=>mostrar('recall',{zone:'C',grade:g,subject:f.materia});
    return `<section class="fila-informe">
     <div class="titulo-informe">${simboloCurso(f.materia,'md')}<div><h3>${escapar(f.materia)}</h3><span>${f.vistos} de ${f.temas} temas estudiados</span></div></div>
     ${f.respondidas?`<p><b>${f.propias} de ${f.respondidas}</b> bien sin pista</p>
     ${barraAvance(f.propias,f.respondidas,f.materia+' · Aciertos sin pistas')}
     <p class="fine">${f.pistas} bien con pista · ${f.pendientes} por corregir · ${f.vencidas} para recordar</p>`:'<p class="fine">Aún no has respondido preguntas de este curso.</p>'}
     <div class="botones-informe">${crearBoton('Ver temas',()=>abrirCurso('C',g,f.materia),'plain')}
     ${numero?crearBoton('Repasar ('+numero+')',repasar,'outline'):crearBoton(f.respondidas?'Otra práctica':'Diagnóstico',()=>practicarInforme(g,f.materia),'outline')}</div>
    </section>`;
  }).join(''):`<p class="small muted">${vistaActual.filtro==='nuevo'?'Ya practicaste en todos los cursos activos.':'No tienes repasos pendientes para hoy.'}</p>`}
  </div>
  ${aviso('Las preguntas en blanco se cuentan por corregir. Las que acertaste sin pista pueden reaparecer para recordar lo aprendido. Este informe describe tu práctica en Kantu y carece de valor oficial.')}
 `,cls:'article informe'};
}

// Hoja A4 autocontenida. El texto se convierte en cadenas hexadecimales
// WinAnsi para conservar las tildes y las eñes con las fuentes base de PDF.
function crearPdfInforme(r){
 const tinta='.082 .184 .227',jade='.035 .412 .361',gris='.297 .383 .424',oro='.570 .286 .039',ladrillo='.660 .202 .132',papel='1 1 1';
 const ordenes=[],alto=842;
 const lienzo=document.createElement('canvas').getContext('2d');
 function caja(x,y,ancho,h,color){
   ordenes.push(color+' rg '+[x,alto-y-h,ancho,h].join(' ')+' re f');
 }
 function convertir(s){
   const caracteres={'…':133,'‘':145,'’':146,'“':147,'”':148,'–':150,'—':151,'−':45,'→':62,'≠':63,'•':149,'₀':48,'₁':49,'₂':50,'₃':51};
   return Array.from(String(s).normalize('NFC')).map(letra=>{
     let n=letra.charCodeAt(0);
     return (caracteres[letra]||(n>255||n<32?32:n)).toString(16).padStart(2,'0');
   }).join('');
 }
 function linea(x,y,valor,tamano=11,color=tinta,negrita=false,limite=510,centrado=false){
   let t=String(valor);
   lienzo.font=(negrita?'bold ':'')+tamano+'px Arial, sans-serif';
   const ancho=()=>lienzo.measureText(t).width;
   if(ancho()>limite){
     while(t.length>1&&ancho()>limite-tamano)t=t.slice(0,-1);
     t=t.trim()+'…';
   }
   if(centrado)x-=ancho()/2;
   ordenes.push('BT /F'+(negrita?2:1)+' '+tamano+' Tf '+color+' rg '+x.toFixed(2)+' '+(alto-y)+' Td <'+convertir(t)+'> Tj ET');
 }
 caja(0,0,595,7,jade);
 caja(37,32,10,20,jade);caja(50,27,10,25,jade);caja(63,37,10,15,oro);
 linea(83,47,'Kantu Perú',16,jade,true);
 linea(393,45,'Informe de práctica  ·  '+r.fecha,10,gris,true,175);
 linea(35,89,'Mi avance en '+nombreGrado(r.grado),24,tinta,true);
 linea(36,110,r.vistos+' de '+r.temas+' temas marcados como estudiados en tus cursos activos.',11,gris);
 const numeros=[['PREGUNTAS',r.respondidas,tinta,'0.94 0.96 0.97'],['BIEN SIN PISTA',r.propias,jade,'0.88 0.96 0.93'],['BIEN CON PISTA',r.pistas,oro,'1 .953 .862'],['POR CORREGIR',r.pendientes,ladrillo,'1 .919 .886']];
 numeros.forEach(([titulo,cifra,color,fondo],i)=>{
  let x=36+132*i;
  caja(x,129,125,68,fondo);linea(x+12,149,titulo,9,color,true);linea(x+12,181,cifra,24,color,true);
 });
 linea(36,217,'Se cuenta una sola vez cada pregunta, según el último intento corregido.',10,gris);
 linea(36,248,'Resultados por curso',16,tinta,true);
 caja(36,260,521,26,jade);
 linea(45,277,'Curso',10,papel,true);
 const centros=[288,364,438,513];
 ['Preguntas','Sin pista','Con pista','Por corregir'].forEach((t,i)=>linea(centros[i],277,t,10,papel,true,78,true));
 r.filas.forEach((f,i)=>{
   const y=286+23*i;
   if(i%2===0)caja(36,y,521,23,'.953 .969 .969');
   linea(45,y+15,f.materia,10,tinta,false,199);
   [f.respondidas,f.propias,f.pistas,f.pendientes].forEach((n,j)=>linea(centros[j],y+15,f.respondidas?n:'–',10,j?[tinta,jade,oro,ladrillo][j]:tinta,true,62,true));
 });
 const y=286+23*r.filas.length;
 caja(36,y,521,1,'.75 .81 .82');
 linea(36,y+18,'El guion indica que aún no hay práctica corregida en ese curso.',10,gris);
 const pos=Math.max(524,y+43);
 linea(36,pos,'Qué practicar después',16,tinta,true);
 if(r.sugerencias.length){
   r.sugerencias.forEach((s,i)=>{
    const k=pos+15+i*43;
    caja(36,k,3,32,jade);
    linea(47,k+11,s.materia+'  ·  '+motivoDeRepaso(s),10,jade,true,492);
    linea(47,k+27,s.titulo,11,tinta,false,496);
   });
 }else{
   linea(36,pos+24,r.respondidas?'Prueba otro tema o revisa la fecha de tu próximo repaso.':'Resuelve un diagnóstico por curso para encontrar tu punto de partida.',12,tinta);
 }
 if(r.logros.length){
   linea(36,755,'Práctica completa sin pistas  ·  '+r.logros[0].materia,10,jade,true);
   linea(36,771,r.logros[0].titulo,11,tinta,false,518);
 }
 caja(36,786,521,1,'.75 .81 .82');
 linea(36,803,'Informe personal generado en el dispositivo. Las preguntas en blanco figuran por corregir.',9.5,gris);
 linea(36,817,'Resultados de práctica en Kantu Perú. Este documento carece de valor oficial.',9.5,gris);
 const contenido=ordenes.join('\n')+'\n';
 const partes=[
  '<< /Type /Catalog /Pages 2 0 R /Lang (es-PE) >>',
  '<< /Type /Pages /Count 1 /Kids [3 0 R] >>',
  '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>',
  '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>',
  '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>',
  '<< /Length '+contenido.length+' >>\nstream\n'+contenido+'endstream',
  '<< /Title <'+convertir('Mi avance en '+nombreGrado(r.grado)) +'> /Creator <'+convertir('Kantu Perú')+'> >>'
 ];
 let pdf='%PDF-1.4\n',tabla=['0000000000 65535 f '];
 partes.forEach((contenido,i)=>{
   tabla.push(String(pdf.length).padStart(10,'0')+' 00000 n ');
   pdf+=(i+1)+' 0 obj\n'+contenido+'\nendobj\n';
 });
 let inicio=pdf.length;
 pdf+='xref\n0 '+tabla.length+'\n'+tabla.join('\n')+'\ntrailer\n<< /Root 1 0 R /Info 7 0 R /Size '+tabla.length+' >>\nstartxref\n'+inicio+'\n%%EOF\n';
 return pdf;
}
function guardarInforme(r){
 const pdf=crearPdfInforme(r);
 if(esAndroid&&typeof window.Kantu.informe==='function'){
   window.Kantu.informe(btoa(pdf));
   return;
 }
 const enlace=document.createElement('a');
 enlace.href=URL.createObjectURL(new Blob([pdf],{type:'application/pdf'}));
 enlace.download='Mi avance en Kantu - '+nombreGrado(r.grado)+'.pdf';
 enlace.click();setTimeout(()=>URL.revokeObjectURL(enlace.href),15000);
}

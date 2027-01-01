// La coma decimal y el espacio de millares siguen la escritura escolar peruana.
// Comparamos por productos cruzados para conservar incluso las fracciones periódicas.
function mismoNumero(entrada,esperado,conPotencias=false){
 function parte(texto){
   let valor=texto.trim();
   const signo=valor.startsWith('-')?-1:1;
   valor=valor.replace(/^[+-]/,'');
   if(!/^(?:(?:\d+|\d{1,3}(?:[ \u00a0\u202f\u2009]\d{3})+)(?:[.,]\d*)?|[.,]\d+)$/.test(valor))return null;
   const [entero,decimal='']=valor.replace(/\s/g,'').split(/[.,]/);
   return {cifras:(entero+decimal).replace(/^0+(?=\d)/,''),decimales:decimal.length,signo};
 }
 function leer(valor){
   const texto=String(valor).trim().replace(/[−–]/g,'-').replace(/⁄/g,'/');
   if(!texto||texto.length>180)return null;
   if(conPotencias&&!texto.includes('/')){
     // Solo se lee un número y su potencia de diez. No se ejecutan expresiones.
     const larga=texto.replace(/^([+-])10(?=\s*\^|[⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹])/,(_,signo)=>signo+'1×10').match(/^(?:(.+?)\s*[xX×·*]\s*)?10(?:\s*\^\s*([+-]?\d{1,3})|([⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]{1,3}))$/);
     const corta=texto.match(/^(.+?)[eE]([+-]?\d{1,3})$/);
     const escrita=larga||corta;
     if(escrita){
       const factor=parte(escrita[1]===undefined?'1':escrita[1]);
       if(!factor)return null;
       const potencia=Number(escrita[2]||escrita[3].normalize('NFKC').replace('−','-'));
       return {arriba:factor.cifras,abajo:'1',ceros:potencia-factor.decimales,signo:factor.signo};
     }
   }
   const trozos=texto.split('/');
   if(trozos.length>2)return null;
   const a=parte(trozos[0]),b=parte(trozos.length===2?trozos[1]:'1');
   if(!a||!b||b.cifras==='0')return null;
   return {arriba:a.cifras,abajo:b.cifras,ceros:b.decimales-a.decimales,signo:a.signo*b.signo};
 }
 // También funciona con versiones de Android que aún no tienen BigInt.
 function producto(a,b){
   const casillas=new Array(a.length+b.length).fill(0);
   for(let i=a.length-1;i>=0;i--)for(let j=b.length-1;j>=0;j--){
      const suma=Number(a[i])*Number(b[j])+casillas[i+j+1];
      casillas[i+j+1]=suma%10;casillas[i+j]+=Math.floor(suma/10);
   }
   return casillas.join('').replace(/^0+(?=\d)/,'');
 }
 const a=leer(entrada),b=leer(esperado);
 if(!a||!b)return false;
 if(a.arriba==='0'||b.arriba==='0')return a.arriba===b.arriba;
 if(a.signo!==b.signo)return false;
 const diferencia=a.ceros-b.ceros;
 return producto(a.arriba,b.abajo)+'0'.repeat(Math.max(0,diferencia))===producto(b.arriba,a.abajo)+'0'.repeat(Math.max(0,-diferencia));
}

function permitePotencias(q){
 return q.zone==='U'||q.zone==='A'||(q.zone==='C'&&q.grade>=9&&['Matemática','Ciencia y Tecnología'].includes(q.subject));
}
function coincideRespuesta(q,valorActual){
 if(valorActual===null||valorActual===undefined||String(valorActual).trim()==='')return false;
 if(q.type==='choice')return Number(valorActual)===q.correct;
 if(q.type==='number')return q.answers.some(v=>mismoNumero(valorActual,v,permitePotencias(q)));
 const f=q.strict?s=>String(s).normalize('NFC').trim().replace(/\s+/g,' '):s=>fraseNormalizada(s).replace(/^[¡¿"“«]+|[,.!?”"»]+$/g,'').trim();
 return q.answers.some(v=>f(valorActual)===f(v));
}
function registrarRespuesta(q,valorActual,conApoyo=false){
 const ok=coincideRespuesta(q,valorActual);
 let a=S.logs[q.id]||{tried:0,ok:0,together:0};
 programarRepaso(a,ok,conApoyo,Date.now());
 a.tried++;if(ok)a.ok++;
 a.last=ok;a.assist=conApoyo;a.when=Date.now();a.together=ok&&!conApoyo?(a.together||0)+1:0;
 if(!ok)a.fails=(a.fails||0)+1;
 if(conApoyo)a.helps=(a.helps||0)+1;
 S.logs[q.id]=a;contarActividad();return ok;
}
function cursoEnPractica(curso,seleccion=''){
 // El idioma de los simulacros mixtos y el reto del día se mantiene en español.
 return curso!=='Inglés'||seleccion==='Inglés';
}
function preguntasRepaso(z='',g=0){
 return Object.keys(S.logs).filter(id=>{let q=preguntas.get(id);let a=S.logs[id];return q&&cursoEnPractica(q.subject)&&(!z||q.zone===z)&&(!g||q.grade===g)&&(q.zone!=='C'||materiaActiva(q))&&(!a.last||a.assist);}).sort((a,b)=>S.logs[b].when-S.logs[a].when);
}
function estadisticasEstudio(z='',g=0){
 let intentos=0,aciertos=0,libre=0,porCurso=new Map();
 for(let id of Object.keys(S.logs)){
    const q=preguntas.get(id),medida=S.logs[id];if(!q||z&&q.zone!==z||g&&q.grade!==g)continue;
    intentos+=medida.tried;aciertos+=medida.ok;if(medida.last&&!medida.assist)libre++;
    if(!porCurso.has(q.topicKey))porCurso.set(q.topicKey,{q,right:0,tries:0,miss:0});
    const elemento=porCurso.get(q.topicKey);elemento.right+=medida.ok;elemento.tries+=medida.tried;
    if(!medida.last||medida.assist)elemento.miss++;
 }
 return {tries:intentos,right:aciertos,free:libre,byCourse:Array.from(porCurso.values()).sort((a,b)=>b.miss-a.miss||a.right/a.tries-b.right/b.tries)};
}
function vistaPractica(){
 let z=S.zone,enCurso=S.current,porResolver=preguntasRepaso(z,z==='C'?S.grade:0);
 let subtituloCorto=z==='C'?nombreGrado(S.grade):z==='A'?(db.get(S.univ)||D.schools[0]).short:(db.get(S.major)||{name:'Todas las carreras'}).name;
 let n=estadisticasEstudio(z,z==='C'?S.grade:0);
 return {bar:barraPrincipal('Práctica'),body:`${pestanasSeccion()}
 ${enCurso?`<div class="carry">${filaConEnlace('Continuar prueba',enCurso.title+' · '+Object.keys(enCurso.answers).length+' de '+enCurso.ids.length,'circle-play',reanudarPrueba)}</div>`:''}
 ${z==='C'?selectorDeGrado():''}
 <section class="plan-box"><div class="line"><span class="plan-icon">${crearIcono('target',28)}</span>${crearEtiqueta(subtituloCorto)}</div>
 <h2>${z==='C'?'Práctica por curso':z==='A'?'Prepara tu admisión':'Repasa tu carrera'}</h2>
 <p>${z==='C'?'Elige el curso y prueba con alternativas, palabras y cálculos.':z==='A'?'Entrena con ayuda o simula un examen con tiempo.':'Elige tus cursos y responde preguntas sobre lo estudiado.'}</p>
 ${crearBoton('Preparar prueba'+crearIcono('sliders-horizontal',19),()=>configurarPrueba(z),'solid wide')}</section>
 ${encabezado('Para hoy')}
 <div class="lines">
 ${enlaceRepaso(z,z==='C'?S.grade:0)}
 ${filaConEnlace('Reto de cinco preguntas','Una selección breve para tu nivel','zap',()=>iniciarRetoDiario(z,S.grade))}
 ${filaConEnlace('Repasar mis errores',porResolver.length?contar(porResolver.length,'pregunta pendiente','preguntas pendientes'):'Aquí aparecerán los temas que necesiten refuerzo','rotate-ccw',()=>porResolver.length?iniciarPrueba(porResolver.slice(0,30),'Repaso personal',z,'learn',0):mostrar('mistakes',{zone:z,grade:z==='C'?S.grade:0}))}
 ${z==='A'?accesoTextosAdmision()+filaConEnlace('Banco de preguntas',contar(D.bank.length,'pregunta')+' con resolución','book-open-text',()=>mostrar('bank',{zone:'A'}))+filaConEnlace('Exámenes y claves oficiales','Abrir recursos en línea','file-text',()=>mostrar('exams',{zone:'A'})):''}
 ${z==='C'?filaConEnlace('Taller de matemática','Escribe resultados y comprueba cada paso','calculator',()=>configurarPrueba('C',{subject:'Matemática',format:'number'})):''}
 ${filaConEnlace('Mis pruebas','Consulta resultados y explicaciones','history',()=>mostrar('history'))}</div>
 ${porResolver.length?encabezado('Te sugerimos repasar')+consejoRepaso(preguntas.get(porResolver[0])):''}
 ${n.tries?`<p class="fine">Has acertado ${n.right} de ${n.tries} respuestas en este nivel. Incluye todos los intentos y el uso de pistas.</p>`:''}`,cls:'article'};
}
function configurarPrueba(z=S.zone,parametros={}){
 const inicioSesion={zone:z,grade:z==='C'?S.grade:0,subject:'',univ:S.univ||'unmsm',major:S.major,mode:z==='A'?'exam':'learn',size:z==='A'?20:5,level:0,format:'',mins:z==='A'?30:0,...parametros};
 if(parametros.subject&&!parametros.major&&z==='U')inicioSesion.major='';
 if(parametros.ids&&parametros.ids.length)inicioSesion.size=Math.min(inicioSesion.size,parametros.ids.length);
 mostrar('config',inicioSesion);
}
function seleccionarPreguntas(r){
 let z=r.zone;
 if(z==='A'){
   let coleccion=r.ids?r.ids.map(id=>preguntas.get(id)).filter(Boolean):D.bank;
   const u=db.get(r.univ),grupos=distribucionElegida(r);
   const materias=grupos?new Set(grupos.reduce((a,g)=>a.concat(g.subjects),[])):null;
   return coleccion.filter(q=>cursoEnPractica(q.subject,r.subject)&&(!r.subject||q.subject===r.subject)&&(!r.level||q.level===r.level)&&(materias?materias.has(q.subject):!u||r.subject||r.ids||!u.subjects.length||u.subjects.includes(q.subject)));
 }
 let elementos=z==='C'?D.school.filter(d=>d.grade===r.grade&&(materiaActiva(d)||r.subject===d.subject)):D.college.filter(d=>!r.major||(db.get(r.major)||{courses:[]}).courses.includes(d.subject));
 let todos=[];
 for(let d of elementos){if(!cursoEnPractica(d.subject,r.subject)||r.subject&&r.subject!==d.subject)continue;
   for(let id of d.testIds){let q=preguntas.get(id);if(q&&(!r.format||q.type===r.format))todos.push(q);}
 }
 return todos;
}
function completarOpciones(r,valores){Object.assign(r,valores);actualizarVista();}
function vistaConfiguracion(){
 const r=vistaActual,z=r.zone;let seleccionar='';
 if(z==='C')seleccionar+=eleccionGrado(r.grade,g=>completarOpciones(r,{grade:g,subject:'',format:''}));
 if(z==='A'&&!r.ids&&!r.subject)seleccionar+=selector('Universidad',[['','Todas las materias'],...D.schools.map(d=>[d.id,d.short+' · '+d.city])],r.univ,v=>completarOpciones(r,{univ:v,track:''}),'config-univ');
 const grupos=distribucionElegida(r);
 const uni=z==='A'&&!r.ids&&!r.subject?db.get(r.univ):null;
 if(uni?.distribution)seleccionar+=selectorDeArea(uni,r.track,v=>completarOpciones(r,{track:v}));
 if(z==='U')seleccionar+=selector('Carrera',[['','Todos los cursos'],...D.majors.map(m=>[m.id,m.name])],r.major,v=>completarOpciones(r,{major:v,subject:''}),'config-major');
 const materias=z==='C'?sinRepetidos([...clasesDelGrado(r.grade),...r.subject?[r.subject]:[]]):z==='A'?areasPractica:(db.get(r.major)||{courses:cursosUniversidad}).courses.filter(c=>cursosUniversidad.includes(c));
 const general=z==='A'&&r.univ&&!db.get(r.univ)?.subjects.length;
 const mixto=grupos?'Según el área elegida':general?'Práctica general':z==='A'&&r.univ?'Combinación sugerida':'Todos los cursos';
 if(!r.ids)seleccionar+=selector('Curso',[['',mixto],...materias.map(t=>[t,t])],r.subject,v=>completarOpciones(r,{subject:v,format:'',track:''}),'config-sub');
 else seleccionar+=`<p class="small">Práctica en la selección del banco de preguntas.</p>`;
 if(z==='A'){
   seleccionar+=selector('Dificultad',[[0,'Mixta'],[1,'Básica'],[2,'Intermedia'],[3,'Avanzada']],r.level,v=>completarOpciones(r,{level:+v}),'config-level');
 }else if(z==='C'){
   let formatos=sinRepetidos(seleccionarPreguntas({...r,format:''}).map(q=>q.type));
   let nombres={choice:'Marcar alternativas',word:'Completar palabras',number:'Resolver cálculos'};
   if(!formatos.includes(r.format))r.format='';
   seleccionar+=selector('Tipo de pregunta',[['','Práctica variada'],...formatos.map(t=>[t,nombres[t]])],r.format,v=>completarOpciones(r,{format:v}),'config-format');
 }
 if(grupos)seleccionar+='<p class="fine">Las proporciones se adaptan a la cantidad y la dificultad elegidas. Los puntajes son de práctica.</p>';
 let banco=seleccionarPreguntas(r);let limiteSuperior=Math.min(banco.length,100);
 const tamanos=sinRepetidos([5,10,20,30,50,100,limiteSuperior]).filter(n=>n>0&&n<=limiteSuperior);
 let elegido=Math.min(limiteSuperior,r.size);
 if(elegido&&!tamanos.includes(elegido))tamanos.push(elegido);
 let modalidad=r.mode==='exam',tituloVisible=nombrePrueba(r);
 return {bar:barraInterior('Preparar prueba'),body:`<div class="config">
 ${selectorSegmentado([['learn','Con ayuda'],['exam','Simulacro']],r.mode,v=>completarOpciones(r,{mode:v,mins:v==='exam'?Math.ceil(Math.max(5,elegido)*1.5):0}),'level-controls','Modo de práctica')}
 <p class="small">${modalidad?'Responde dentro del plazo. Revisa las soluciones al terminar.':'Comprueba cada respuesta y revisa la explicación antes de continuar.'}</p>
 ${seleccionar}<span class="select-label">Cantidad de preguntas</span>
 ${grupoFiltros(tamanos.map(n=>[n,n]),elegido,n=>completarOpciones(r,{size:n,mins:r.mins?Math.ceil(n*1.5):0}),'numeric')}
 ${modalidad?selector('Duración',sinRepetidos([0,5,10,15,20,30,45,60,90,120,180,r.mins]).sort((a,b)=>a-b).map(m=>[m,m?m+' minutos':'Sin cronómetro']),r.mins,v=>completarOpciones(r,{mins:+v}),'timer-select'):''}
 <p class="fine">${banco.length?contar(banco.length,'pregunta disponible','preguntas disponibles')+' en esta selección.':'No hay preguntas para esta combinación. Prueba otra dificultad.'} ${z==='A'?'Son ejercicios originales. La distribución y la puntuación son orientativas. Inglés solo se incluye si eliges ese curso.':''}</p>
 ${modalidad&&r.mins?aviso('El tiempo sigue corriendo si sales. Al agotarse, se corrigen tus respuestas guardadas.','timer'):''}
 ${crearBoton(crearIcono('play',19)+'Empezar'+(elegido?' ('+elegido+')':''),()=>{
     if(!elegido)return;
     const identificadores=grupos?muestraPorArea(banco,elegido,grupos,r.mode==='learn'):elegirMuestra(banco,elegido,z==='A'&&!r.subject&&!r.ids?db.get(r.univ):null,r.mode==='learn');
     if(z==='C'){S.grade=r.grade;S[r.grade<7?'primary':'secondary']=r.grade;}
     if(z==='A'&&r.univ&&!r.ids&&!r.subject)S.univ=r.univ;
     iniciarPrueba(identificadores,tituloVisible,z,r.mode,modalidad?r.mins:0);
 },'solid wide first',banco.length?'':'disabled')}
 </div>`,cls:'article'};
}
function nombrePrueba(r){
 if(r.subject)return r.subject+(r.zone==='C'?' · '+nombreGrado(r.grade):'');
 if(r.zone==='C')return 'Repaso de '+nombreGrado(r.grade);
 if(r.zone==='U')return (db.get(r.major)||{name:'Repaso universitario'}).name;
 if(r.ids)return 'Selección de admisión';
 if(distribucionElegida(r))return db.get(r.univ).short+' · '+r.track;
 if(r.univ&&db.get(r.univ)?.subjects.length===0)return 'Práctica general · '+db.get(r.univ).short;
 return 'Admisión'+(r.univ&&db.has(r.univ)?' · '+db.get(r.univ).short:'');
}
function elegirMuestra(banco,n,universidad=null,adaptativo=false,aleatorio=Math.random){
 const visitados=new Set(),elementos=[];
 const peso=universidad?universidad.subjects:[];
 const bancos=agrupar(mezclar(banco,aleatorio),q=>q.subject);
 const orden=sinRepetidos([...peso,...bancos.keys()]).filter(t=>bancos.has(t));
 let ciclo=mezclar(orden,aleatorio);
 if(peso.length)ciclo=ciclo.concat(mezclar(peso.filter((t,i)=>peso.indexOf(t)!==i&&bancos.has(t)),aleatorio));
 const gradoDificultad=q=>{const s=S.logs[q.id];return !s?1:!s.last||s.assist?0:2;};
 let aprobado=0;
 while(elementos.length<n&&aprobado<banco.length){
   let movido=false;
   for(let t of ciclo){
    let a=bancos.get(t);if(!a||!a.length)continue;
    let mejor=0,inferior=1e9;
    for(let i=0;i<a.length;i++){
      const q=a[i],llave=q.subject+'#'+q.topic;
      let puntaje=(visitados.has(llave)?5:0)+(adaptativo?gradoDificultad(q):0);
      if(puntaje<inferior){mejor=i;inferior=puntaje;}
      if(inferior===0)break;
    }
    let q=a.splice(mejor,1)[0];visitados.add(q.subject+'#'+q.topic);elementos.push(q.id);
    movido=true;if(elementos.length===n)break;
   }
   if(!movido)break;aprobado++;
 }
 return mezclar(elementos,aleatorio);
}


// El marco no altera el archivo original. La escala se limita a la vista.
const paresAtlas=[
 ['p548','p550','Compara el color del pelaje y las orejas. ¿Qué información adicional aporta la ficha para distinguir una especie doméstica de una silvestre?'],
 ['p522','p528','Busca dónde el pajonal cubre casi todo el suelo y dónde se ve la roca desnuda. ¿Qué papel podría cumplir el relieve?'],
 ['p514','p551','Las dos forman cojines. Identifica roca y agua alrededor. ¿Cómo averiguarías si requieren la misma cantidad de humedad?'],
 ['p518','p530','Sigue el contorno de una fronde de cada helecho. ¿Cómo dibujarías las divisiones más pequeñas con figuras geométricas?'],
 ['p523','p540','Elige un pétalo de forma especial en cada orquídea. ¿Cuál parece formar una bolsita y cuál presenta un borde muy ondulado?'],
 ['p524','p526','En ambas plantas hay hojas compuestas. ¿En cuál salen los folíolos de un mismo punto y en cuál se ordenan a lo largo de un eje?'],
 ['p537','p552','Observa los tallos que sostienen los granos de arroz y de trigo. Compara una panícula ramificada con una espiga.'],
 ['p553','p552','Compara las aristas de cada espiga. Revisa los lugares donde se hicieron las fotos antes de explicar las diferencias entre los campos.'],
 ['p536','p569','El culantro y el huacatay se usan en la cocina peruana. Examina dos hojas y señala una semejanza. ¿Qué característica de las hierbas no se puede fotografiar?'],
 ['p562','p541','En ambas hortalizas se comen partes de las hojas. Compara el lugar donde se concentran las partes más gruesas y las nervaduras.'],
 ['p563','p545','Observa los centros de ambas inflorescencias. ¿Cuál de las imágenes ofrece además evidencia de una visita de insectos?'],
 ['p566','p567','El color resalta en ambas plantas. ¿Dónde se observan pétalos grandes y dónde brácteas que rodean flores pequeñas?'],
 ['p067','p556','Compara el contorno del cuerpo y la forma de la cabeza. ¿Qué pistas ofrece cada fotografía sobre el medio acuático de estos mamíferos?'],
 ['p561','p570','Compara las laderas donde están los venados. Busca rasgos del pelaje y de la postura que te ayuden a distinguirlos.'],
 ['p054','p568','Examina las manchas del cuerpo de los dos felinos. ¿Cuáles forman bandas alargadas? ¿Cuáles se parecen a rosetas?'],
 ['p211','p212','¿En cuál se encuentran las evidencias bajo tierra y en cuál se presentan al público? Busca diferencias en los materiales del edificio y del terreno.'],
 ['p235','p213','Describe dos rasgos de los rostros. ¿Cómo cambia el volumen al pasar de una vasija a un muro?'],
 ['p257','p296','Observa el punto de vista de la plaza y el punto de vista del pintor. ¿Qué otros documentos consultarías sobre Cajamarca en 1533?'],
 ['p214','p008','Compara la forma de intervenir en el paisaje. ¿Qué detalles de cada conjunto se verían mejor desde lo alto?'],
 ['p210','p242','Localiza el lugar que ocupan las estructuras funerarias. ¿Cómo se relaciona con el relieve que las rodea?'],
 ['p010','p220','Busca dos formas de construir en la ladera de Písac. ¿Qué líneas siguen la pendiente? ¿Cuáles crean un nivel para caminar?'],
 ['p020','p280','Describe las piezas, los materiales visibles y las divisiones de cada objeto. ¿Qué falta saber antes de asignarles una regla para contar?'],
 ['p206','p025','¿Cómo se relacionan las construcciones de tierra con los edificios de la ciudad actual? Identifica una pista de su escala.'],
 ['p032','p080','Compara el uso del suelo en Cusco. ¿Qué productos de la zona agrícola podrían circular por la ciudad?'],
 ['p044','p047','Busca diferencias en la fibra, las orejas y la silueta. ¿Sería suficiente una foto para medir el tamaño real de cada animal?'],
 ['p052','p059','Compara el agua y la vegetación. ¿Qué evidencia extra buscarías para explicar el tipo de agua que hay en cada sitio?'],
 ['p264','p224','Observa las distancias entre los bailarines, el vestuario y el uso de la calle. ¿Qué detalle del ritmo sería imposible decidir con una foto?'],
 ['p222','p238','Fíjate en los balcones. Señala una forma que se repita y un uso distinto de la madera en cada fachada.'],
 ['p281','p252','Sigue una línea del diseño y localiza un motivo que se repita. ¿Qué tendrías que preguntar a las personas que tejieron estas piezas?'],
 ['p108','p293','¿Qué puedes averiguar sobre el escritor en un retrato y qué encuentras en la cubierta de su libro? Localiza dos pistas.'],
 ['p275','p277','Compara boca, asas y cuerpo de cada vasija. ¿Qué motivos decoran sus superficies?'],
 ['p087','p000','Observa las embarcaciones. ¿Qué tareas distintas podrían realizar y qué detalles te permiten sugerirlo?'],
 ['p237','p229','¿Qué elementos permiten hablar de diferentes etapas en la historia de la ciudad del Cusco? Separa tus observaciones de tus hipótesis.'],
 ['p636','p657','Compara el pico y el cuello de estos dos zambullidores que no vuelan. ¿Dónde queda el lago asociado con cada especie?'],
 ['p640','p641','Localiza el pico, las alas y el borde del agua. ¿Qué elementos visibles te darían pistas del ambiente y cuáles confirmarías en la ubicación de cada foto?'],
 ['p643','p645','Describe los relieves de la cabeza y la posición de los ojos. ¿Desde dónde se hizo cada toma y cómo afecta eso a la comparación de los hocicos?'],
 ['p651','p661','Compara las marcas de la cabeza, las patas y el caparazón de estas dos tortugas de agua dulce. ¿Cómo cambia la comparación si una es una cría?'],
 ['p655','p666','Busca una franja blanca en un ala y manchas en la otra. Elige un rasgo adicional para distinguir a estas dos palomas en un parque.'],
 ['p656','p665','Una fotografía muestra crestas en el dorso y la otra placas. Localiza las aletas que ambas tortugas marinas usan para desplazarse.'],
 ['p664','p675','Observa los perfiles de estos dos peces que filtran alimento. Identifica sus aletas pectorales y describe cómo cambia la silueta de cada uno.'],
 ['p660','p683','Compara las zonas claras y oscuras en el pico de los dos tucanes. ¿Qué rasgos identificas en las dos aves a pesar del tamaño diferente de las fotografías?'],
 ['p684','p687','Dibuja el contorno de los peces. Mira el perfil de las aletas para explicar cuál parece más alto en proporción a su longitud.'],
 ['p639','p628','En estos dos carroñeros observa la cantidad de plumas sobre la cabeza y los colores del pico. ¿Cómo influye en la comparación que una foto se haya tomado en un zoológico?'],
 ['p650','p659','Busca una semejanza en las patas de estas aves de humedal y una diferencia en la forma del pico. ¿Qué haría falta para comparar sus alturas reales?'],
 ['p638','p652','Describe el tamaño de los ojos comparado con el rostro de estos primates. Consulta la ficha antes de proponer en qué momento del día se desplazan.'],
 ['p692','p706','Compara los colores de las patas y el dorso de estas dos ranas amazónicas. ¿En qué partes notas manchas, líneas o áreas de un solo color?'],
 ['p693','p696','Busca los barbillones en el bagre de la primera ilustración. Compara la ubicación de su boca con la del boquichico. ¿Qué datos faltan para conocer su dieta?'],
 ['p695','p694','Los dos son reptiles. Distingue cómo se ve la luz sobre sus escamas y qué partes del cuerpo usaría cada uno para desplazarse.'],
 ['p698','p701','¿Qué valvas se abren como un abanico y cuáles son alargadas? Elige dos rasgos que permitan clasificarlas aunque cambie el color.'],
 ['p700','p707','Fíjate en las aletas y en la altura del cuerpo del paco y la gamitana. ¿Qué datos pedirías a un especialista para confirmar la identificación?'],
 ['p704','p706','Dibuja ambas ranas guiándote por sus patas posteriores. ¿Cuál de las fotos se tomó bajo el agua y qué pistas se ven en el entorno?'],
 ['p705','p656','Compara la superficie del dorso de la carey con la de la tortuga laúd. ¿En cuál puedes distinguir placas y en cuál crestas longitudinales?'],
 ['p708','p712','Busca los anillos en el cuerpo de las dos lombrices. ¿Qué parte conservarías al dibujar un anélido sin distinguir una especie en particular?'],
 ['p713','p722','Compara cómo se apoyan el abejorro y la abeja de miel en las flores. Busca la zona del cuerpo que podría tocar las anteras.'],
 ['p715','p718','Localiza la cabeza, el tórax y el abdomen en dos escarabajos. ¿Qué cambia si incluyes los cuernos al comparar su longitud?'],
 ['p716','p479','Ambas imágenes muestran árboles altoandinos. Revisa el país y la especie de cada ficha. ¿Qué rasgos del paisaje parecen compartidos?'],
 ['p721','p725','Observa la roca y el fango que rodean a cada cangrejo. Averigua cómo influye el tipo de suelo en el refugio que puede usar cada especie.'],
 ['p726','p698','Los dos son moluscos bivalvos. ¿Qué diferencias notas entre las proyecciones de la concha de Spondylus y el relieve de la concha de abanico?'],
 ['p800','p812','Compara la silueta oscura de la Luna durante el eclipse de Sol con su aspecto cerca de la fase llena. Dibuja la posición de los tres astros en cada caso.'],
 ['p801','p802','En una imagen se ve casi todo el disco solar y en la otra una región activa. ¿Qué se gana y qué se pierde al aumentar la escala de observación?'],
 ['p803','p820','Una imagen reúne a Júpiter con sus lunas y otra reúne los planetas con el Sol. ¿Qué diferencias hay entre los movimientos que siguen estos cuerpos?'],
 ['p804','p817','¿Qué rasgos de las imágenes de Ío y Europa permiten distinguirlas? Busca en sus fichas el tipo de actividad que se investiga en cada una.'],
 ['p805','p812','Localiza regiones con cráteres en Mercurio y la Luna. ¿Es posible averiguar solo con estas vistas cuál de los dos cuerpos es más grande?'],
 ['p806','p807','Observa la forma de Deimos y Mimas. Elige el más redondeado y localiza el cráter más llamativo. ¿Por qué no basta la forma para conocer su masa?'],
 ['p808','p811','Vesta y Ceres están en el cinturón principal de asteroides. Compara sus contornos y consulta la clasificación que recibe cada cuerpo.'],
 ['p809','p815','Compara una reconstrucción de radar con una imagen de Marte obtenida mediante filtros. ¿Cómo se produjo el color en cada caso?'],
 ['p810','p824','Identifica los anillos alrededor de Saturno. Busca en la imagen detallada la franja de separación que queda entre las regiones A y B.'],
 ['p813','p816','Sigue los surcos de Ganímedes y busca las marcas circulares en Calisto. ¿Cómo representarías esas diferencias en un dibujo pequeño?'],
 ['p815','p818','En la primera imagen se observa gran parte de un planeta. En la otra, un solo volcán. ¿Qué pistas servirían para ubicar el monte Olimpo en un mapa de Marte?'],
 ['p819','p822','Sigue las bandas de nubes de Júpiter y mira el detalle de la Gran Mancha Roja. ¿Cómo describirías la dirección de las bandas que rodean el óvalo?'],
 ['p821','p812','Distingue en qué imagen se observan nubes y en cuál se aprecian cráteres. Anota una diferencia entre las superficies y otra entre sus atmósferas.'],
 ['p823','p825','Ambas muestran restos de explosiones estelares. ¿Qué formas se repiten? Explica por qué no se pueden deducir distancias comparando solo los colores.'],
 ['p825','p827','Busca un filamento en la nebulosa del Cangrejo y una zona oscura en la de Orión. ¿Qué fase de la vida de las estrellas ayuda a observar cada una?'],
 ['p831','p827','Una fotografía muestra el instrumento y otra lo que registró. Localiza qué componentes recolectan luz para estudiar el cielo y cuáles se usan para producir electricidad.'],
 ['p855','p039','Observa el entorno de la arqueóloga Ruth Shady y la vista de Caral. ¿Qué indicios de la organización del espacio se aprecian mejor desde lejos?'],
 ['p837','p838','Compara las zonas claras de Plutón y de su luna Caronte. Si sus diámetros miden cerca de 2380 km y 1210 km, ¿cómo los dibujarías a la misma escala?'],
 ['p842','p841','Busca bandas, manchas y bordes en las vistas de Urano y Neptuno. ¿Qué parte de tu descripción podría cambiar al procesar los colores de otra forma?'],
 ['p851','p857','Compara las dos Nubes de Magallanes. Dibuja en cada caso el borde de la región más luminosa y explica si la luz se concentra hacia el centro o hacia un extremo.'],
 ['p848','p831','Señala el soporte del telescopio terrestre y los paneles del Hubble. ¿Qué ventaja ofrece observar desde fuera de la atmósfera? ¿Qué parte resulta más difícil de reparar?'],
 ['p836','p840','Encuentra en Encélado una marca que permita estudiar su superficie. ¿Qué impide identificar una marca similar en esta vista de Titán? Ambas lunas giran alrededor de Saturno.'],
 ['p826','p845','Traza desde la zona más luminosa de cada cometa las direcciones en que se extienden sus colas. ¿En cuál de las fotografías logras distinguir dos?'],
 ['p821','p835','Compara las nubes y continentes que se ven desde Orión con la vista de la Tierra desde el Apolo 17. ¿Qué referencia geográfica usarías para orientar las dos imágenes?'],
 ['p839','p831','Reconoce en la estación y el telescopio las superficies que captan energía solar. ¿Qué formas se repiten y qué diferencias se explican por la tarea de cada uno?'],
 ['p859','p845','Localiza la superficie del núcleo del cometa 67P y luego las colas del Hale-Bopp. ¿Qué cambia cuando se fotografía un cometa muy de cerca o desde la Tierra?'],
 ['p863','p857','Señala el eje de la galaxia de Andrómeda y compara su silueta con la de la Gran Nube de Magallanes. ¿Por qué el tamaño en estas dos fotos no permite comparar sus diámetros reales?'],
 ['p875','p879','En una obra, el pintor se representó a sí mismo. En la otra, Francisco Laso retrató a Ignacio Merino. Compara la dirección de la mirada y traza las zonas de luz en ambas caras.'],
 ['p867','p901','¿Cuál de los hermanos Santa Cruz aparece actuando ante un micrófono? Usa ambas fichas para redactar una breve introducción sobre el proyecto que compartieron.'],
 ['p861','p870','Distingue las señales de una entrevista y de una presentación en vivo. ¿Qué preguntas harías a cada artista sobre su forma de investigar la música peruana?'],
 ['p868','p887','Compara las iniciativas educativas de Elvira García y García y María Jesús Alvarado. Señala qué información proviene de las fichas y qué puedes afirmar a partir de los retratos.'],
 ['p885','p874','Aurora Cáceres y Angélica Palma escribieron y publicaron sus ideas. ¿Qué dato de sus vidas no se deduce del modo en que fueron fotografiadas? Busca una fuente escrita para sustentarlo.'],
 ['p866','p897','Investiga qué responsabilidad asumieron estos dos pintores en la Escuela de Bellas Artes. Ordena sus periodos y señala una diferencia que puedas documentar entre sus propuestas artísticas.'],
 ['p898','p860','Ambos presidieron asambleas constituyentes en el Perú. Compara las fechas y las fuentes de las dos imágenes. ¿Qué documento buscarías para conocer qué se discutió en cada asamblea?'],
 ['p895','p896','Compara ambos retratos y revisa el orden en que los personajes ejercieron la presidencia. ¿Qué evidencia cronológica tendrías que consultar en vez de guiarte por la vestimenta?'],
 ['p894','p900','Observa el retrato pintado de Manuel Pardo y la fotografía de Nicolás de Piérola. Distingue las técnicas y ubica sus presidencias constitucionales en una línea de tiempo.'],
 ['p1066','p039','Ubica el borde de la plaza circular y una vía de acceso en Bandurria y en Caral. ¿Cuál de las dos fotografías muestra mejor el desnivel?'],
 ['p1089','p1106','Compara el Lanzón y el Obelisco Tello. Señala qué caras quedan ocultas y cómo condiciona la iluminación la lectura de los grabados.'],
 ['p1105','p1052','Compara el formato del bloque de Sechín con el de la estela fotografiada en Chavín. Describe las superficies y busca un contorno grabado.'],
 ['p1087','p1109','Compara la Puerta del Sol de Tiwanaku y la portada de Huánuco Pampa. Revisa cómo se delimitó cada abertura y dónde se unen los bloques.'],
 ['p1092','p213','En la Huaca Cao Viejo mira el edificio y en la Huaca de la Luna el detalle de una superficie. ¿Qué pregunta responderías con cada escala de observación?'],
 ['p1100','p213','Contrasta dos relieves modelados de lugares y tiempos distintos. Identifica curvas, colores y pérdidas de superficie antes de sugerir un significado.'],
 ['p1103','p242','Compara los mausoleos de Revash y los sarcófagos de Karajía. ¿Qué cambia en la forma de las estructuras y qué relación tienen con la pared rocosa?'],
 ['p1108','p010','Compara los andenes y sus accesos en Wiñay Wayna y Písac. Sigue la pendiente natural en cada fotografía.'],
 ['p1204','p1106','Contrasta el decreto de Rosetta y las imágenes talladas del Obelisco Tello. Describe sus superficies sin suponer que todo grabado es escritura.'],
 ['p1239','p1218','Localiza espacios de paso en el Foro Romano y graderías en Pompeya. ¿Qué usos colectivos puedes proponer a partir de esas formas?'],
 ['p1202','p1239','Examina las columnas de Olimpia y las del Foro Romano. ¿Qué otros datos necesitas para saber a qué edificio pertenecía cada conjunto?'],
 ['p1203','p1228','Identifica el mismo zigurat desde lejos y de frente. ¿Qué vista permite entender mejor su relación con la ciudad y cuál ayuda a estudiar los accesos?'],
 ['p1205','p1221','Observa los restos de dos asentamientos. Busca muros contiguos. ¿Qué detalles sobre los recintos se pierden al mirar desde el aire?'],
 ['p1206','p1087','Compara la composición sobre la entrada de Micenas y la Puerta del Sol de Tiwanaku. Describe el relieve sin suponer contacto entre sus constructores.'],
 ['p1208','p1241','Busca rasgos del trabajo de excavación en cada foto. ¿Qué tendrías que registrar antes de retirar un resto de su lugar o cubrir de nuevo las huellas?'],
 ['p1209','p1224','Compara el valle y el delta del Nilo desde dos escalas. ¿Cuándo te conviene una imagen satelital y cuándo una tomada desde la ribera?'],
 ['p1210','p1223','Observa los arcos del acueducto y del puente. ¿Qué pasaba por encima de los arcos en cada caso y qué diferencias de altura aprecias?'],
 ['p1211','p1204','Localiza el relieve de la estela y la escritura en ambas piedras. ¿Qué necesitarías averiguar para interpretar el contenido de cada inscripción?'],
 ['p1212','p1240','Busca el Partenón en la parte alta de la Acrópolis. ¿Qué rasgos del templo se distinguen solo al acercarse y cuáles del entorno se pierden?'],
 ['p1213','p1206','Compara las columnas del pórtico de Cnosos con el motivo del relieve de Micenas. Consulta la ficha antes de interpretar los colores actuales.'],
 ['p1215','p1233','Contrasta los materiales y las formas conservadas en dos ciudades de la civilización del Indo. ¿Qué evidencia se necesitaría para reconstruir sus sistemas de agua?'],
 ['p1219','p1229','Amplía cada tablilla. Compara el número de renglones visibles, los espacios y las zonas dañadas. ¿Cuál de las dos escrituras ha podido leerse?'],
 ['p1220','p1226','Busca diferencias entre excavar en una ladera y levantar una estructura sobre una meseta. ¿Qué parte de cada monumento no se aprecia desde el exterior?'],
 ['p1222','p1250','Sigue las hileras curvas en ambos teatros y localiza las rutas de acceso a las filas. ¿Cómo se relacionan las graderías con el relieve?'],
 ['p1227','p1214','Examina una silueta de animal en cada conjunto. Compara relleno, color y trazo. ¿Qué parte de cada forma podría deberse al relieve de la roca?'],
 ['p1232','p039','Mira cómo se disponen los bloques y los espacios abiertos en ambos sitios. ¿Qué documentos permitirían averiguar la antigüedad de cada conjunto?'],
 ['p1243','p1263','Compara una planta ovalada con una gradería orientada hacia un escenario. ¿Qué tipo de presentación podrías observar desde cada sector?'],
 ['p1252','p1255','Localiza el circo alargado en la maqueta de Tarraco y busca el recorrido de las carreras en Mérida. ¿Qué muestra una reconstrucción y qué permite observar una ruina?'],
 ['p1207','p1239','Busca las zonas donde podían encontrarse los habitantes de Atenas y Roma. ¿Qué otros testimonios consultarías para conocer quiénes tenían derecho a decidir?']
];
function fotoAfin(id,segundo){
 return paresAtlas.find(p=>p.slice(0,2).includes(id)&&(!segundo||p.slice(0,2).includes(segundo))&&db.has(p[0])&&db.has(p[1]));
}
function parejaDeFoto(d){
 const pareja=fotoAfin(d.id);
 return pareja?db.get(pareja[d.id===pareja[0]?1:0]):D.photos.find(x=>x.id!==d.id&&x.area===d.area);
}
function lupaDeFoto(d,id,rotuloVisible,compacto=false){
 const ajustarValor=factor=>{const cuadro=document.getElementById(id);if(cuadro&&cuadro.adjust)cuadro.adjust(factor)};
 return `<section class="atlas-view ${compacto?'small-view':''}" aria-label="${escapar(rotuloVisible)}">
 <div class="lens-window" id="${id}" tabindex="0" role="group" aria-label="Vista de ${escapar(d.title)}. Usa más y menos para ampliar, y las flechas para mover.">
 <img draggable="false" src="${escapar(d.image)}" alt="${escapar(d.title)}"></div>
 <div class="lens-toolbar">
 ${botonIcono('zoom-out','Reducir '+rotuloVisible,()=>ajustarValor(-1),'','disabled')}
 <span aria-live="polite" class="lens-scale">100 %</span>
 ${botonIcono('zoom-in','Ampliar '+rotuloVisible,()=>ajustarValor(1))}
 ${crearBoton(crearIcono('rotate-ccw',16)+'Ajustar',()=>ajustarValor(0),'reset-lens',`aria-label="Ajustar ${rotuloVisible}"`)}
 </div></section>`;
}
function activarLupa(visor){
 if(visor.adjust)return;
 const imagenElemento=$('img',visor),control=visor.nextElementSibling,[menos,mas]=$$('button',control),porcentaje=$('.lens-scale',control);
 const punteros=new Map();
 let etapa=1,dx=0,dy=0,ultimoToque=null,presionado=null,previo=null;
 const acotar=(n,limiteSuperior)=>Math.max(-limiteSuperior,Math.min(limiteSuperior,n));
 const redimensionar=()=>{
   if(!imagenElemento.naturalWidth)return;
   const w=visor.clientWidth,h=visor.clientHeight,escalaActual=Math.min(w/imagenElemento.naturalWidth,h/imagenElemento.naturalHeight);
   const anchoVista=imagenElemento.naturalWidth*escalaActual,alturaVista=imagenElemento.naturalHeight*escalaActual;
   dx=acotar(dx,Math.max(0,(anchoVista*etapa-w)/2));dy=acotar(dy,Math.max(0,(alturaVista*etapa-h)/2));
   imagenElemento.style.width=anchoVista+'px';imagenElemento.style.height=alturaVista+'px';
   imagenElemento.style.transform=`translate3d(${(w-anchoVista)/2+dx}px,${(h-alturaVista)/2+dy}px,0) scale(${etapa})`;
   menos.disabled=etapa<=1;mas.disabled=etapa>=6;
   porcentaje.textContent=Math.round(etapa*100)+' %';
   visor.classList.toggle('enlarged',etapa>1);
 };
 function centrarEn(valorActual,x=0,y=0,arrastreX=0,arrastreY=0){
   const anterior=etapa;
   etapa=Math.min(6,Math.max(1,valorActual));
   dx=x+(dx-x)*etapa/anterior+arrastreX;dy=y+(dy-y)*etapa/anterior+arrastreY;
   redimensionar();
 }
 visor.adjust=sentidoActual=>centrarEn(!sentidoActual?1:sentidoActual>0?etapa*1.6:etapa/1.6);
 visor.redraw=redimensionar;
 function obtener(){
   const puntosGuardados=Array.from(punteros.values());
   if(!puntosGuardados.length)return null;
   const [a,b]=puntosGuardados;
   return b?{x:(a.x+b.x)*.5,y:(a.y+b.y)*.5,d:Math.max(1,Math.hypot(a.x-b.x,a.y-b.y))}:{x:a.x,y:a.y,d:0};
 }
 const punto=e=>{const r=visor.getBoundingClientRect();return{x:e.clientX-r.left-r.width/2,y:e.clientY-r.top-r.height/2}};
 visor.addEventListener('pointerdown',e=>{
   if(e.pointerType==='mouse'&&e.button!==0)return;
   const a=punto(e);visor.setPointerCapture(e.pointerId);punteros.set(e.pointerId,a);
   presionado=punteros.size===1?{...a,stamp:Date.now()}:null;
   if(!presionado)ultimoToque=null;
   previo=obtener();
 });
 visor.addEventListener('pointermove',e=>{
   if(!punteros.has(e.pointerId)||!previo)return;
   const a=punto(e);punteros.set(e.pointerId,a);
   const ahora=obtener();
   const factor=ahora.d&&previo.d?ahora.d/previo.d:1;
   if(presionado&&Math.hypot(a.x-presionado.x,a.y-presionado.y)>7)presionado=null;
   centrarEn(etapa*factor,previo.x,previo.y,ahora.x-previo.x,ahora.y-previo.y);previo=ahora;
 });
 function termino(e){
   if(!punteros.has(e.pointerId))return;
   if(e.type==='pointerup'&&presionado&&Date.now()-presionado.stamp<300){
      if(ultimoToque&&Date.now()-ultimoToque.stamp<355&&Math.hypot(presionado.x-ultimoToque.x,presionado.y-ultimoToque.y)<35){
        centrarEn(etapa>1?1:2.5,presionado.x,presionado.y);ultimoToque=null
      }else ultimoToque=presionado;
   }
   punteros.delete(e.pointerId);presionado=null;previo=obtener()
 }
 for(let evento of ['pointerup','pointercancel','lostpointercapture'])visor.addEventListener(evento,termino);
 visor.addEventListener('keydown',e=>{
   const v={ArrowLeft:[44,0],ArrowRight:[-44,0],ArrowUp:[0,44],ArrowDown:[0,-44]}[e.key];
   if(v){dx+=v[0];dy+=v[1];redimensionar()}
   else if(['+','=','-','0'].includes(e.key))visor.adjust(e.key==='-'?-1:e.key==='0'?0:1);
   else return;
   e.preventDefault();
 });
 imagenElemento.addEventListener('load',redimensionar);redimensionar();
}
window.addEventListener('resize',()=>$$('.lens-window').forEach(el=>el.redraw&&el.redraw()));
function ampliarFoto(d){
 dialogo(d.title,lupaDeFoto(d,'large-atlas','imagen')+`<p class="fine">Toca dos veces o separa los dedos para ampliar. Arrastra para moverte.</p>`,'full lens-dialog');
 activarLupa($('#large-atlas'));
}
function compararFotos(){
 const fotoIzquierda=db.get(vistaActual.id),fotoDerecha=db.get(vistaActual.second)||parejaDeFoto(fotoIzquierda);
 const enunciado=(fotoAfin(fotoIzquierda.id,fotoDerecha.id)||[])[2]||'Señala un parecido y una diferencia que puedas observar. ¿Qué otra fuente te ayudaría a explicar una de esas diferencias?';
 const optar=(d,otro,atributo,indice)=>{
   const entradas=D.photos.filter(t=>t.id!==otro.id).sort((a,b)=>porNombre(a.title,b.title));
   return `<div class="atlas-compare-side"><div class="select">
   <select id="compare-${indice}" aria-label="Imagen ${indice}" ${accion(e=>{vistaActual[atributo]=e.target.value;actualizarVista()},'change')}>${entradas.map(elemento=>`<option value="${elemento.id}" ${elemento.id===d.id?'selected':''}>${escapar(elemento.title)}</option>`).join('')}</select>${crearIcono('chevron-down',18)}</div>
   ${lupaDeFoto(d,'view-'+indice,'imagen '+indice,true)}
   ${crearBoton(crearIcono('info',16)+'Ficha y créditos',()=>abrirRecurso(d.id),'atlas-credit',`aria-label="Ficha y créditos de ${escapar(d.title)}"`)}
   </div>`;
 };
 return {bar:barraInterior('Comparar imágenes',controlLectura(enunciado)),cls:'atlas-compare',hideNav:true,
   after:()=>$$('.lens-window').forEach(activarLupa),
   body:`<div class="atlas-duo">${optar(fotoIzquierda,fotoDerecha,'id','A')}${optar(fotoDerecha,fotoIzquierda,'second','B')}</div>
    ${aviso(escapar(enunciado),'eye','idea')}${bloqueApuntes(fotoIzquierda)}`};
}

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
 ['p1207','p1239','Busca las zonas donde podían encontrarse los habitantes de Atenas y Roma. ¿Qué otros testimonios consultarías para conocer quiénes tenían derecho a decidir?'],
 ["p1247","p297","Compara una vista del bosque y el lago con el primer plano de las aves. ¿Qué permite observar con más detalle cada distancia?"],
 ["p1249","p058","Compara los conos vistos desde arriba y el perfil del Misti. ¿Qué pistas da cada perspectiva sobre las pendientes y la base de un volcán?"],
 ["p1262","p1089","Examina las formas verticales y las marcas sobre la madera y la piedra. ¿Qué detalles del tallado conservan ambas piezas y dónde estaban colocadas?"],
 ["p1270","p339","Lee el letrero de Ticlio y sigue el trayecto del ferrocarril en la otra foto. ¿Qué dato de altura puedes comprobar y qué datos de la ruta faltan?"],
 ["p1277","p283","Compara un monumento con una imagen mural. ¿Qué recurso visual permite destacar un personaje o un acontecimiento en cada espacio?"],
 ["p1278","p1279","Identifica cómo se usan el color, las letras y los límites de la entrada para orientar al público de cada museo."],
 ["p1281","p025","Observa la superficie de dos construcciones de tierra de la costa peruana. ¿Qué partes parecen más protegidas frente al desgaste?"],
 ["p1282","p013","Traza la dirección de la pendiente y busca los muros que crean niveles. ¿Qué se puede deducir sobre los usos de los espacios solo con su forma?"],
 ["p1284","p022","Compara dos vistas del litoral de Piura. ¿Qué indicios de transporte, trabajo o recreación encuentras y qué necesitarías preguntar a la población?"],
 ["p1287","p055","Compara la proporción de nieve, roca y agua en las vistas de las dos lagunas. ¿Por qué el encuadre no permite comparar directamente sus áreas?"],
 ["p1289","p108","Compara la mirada y la iluminación de dos escritores peruanos. Busca un texto de cada uno antes de formular una hipótesis sobre su estilo."],
 ["p1291","p1312","¿Cómo se crean las sombras en el grabado y en el retrato a color? Identifica un cambio de técnica y una semejanza en las poses."],
 ["p1293","p023","Compara un caballo con su cría y otro ejemplar de la misma raza. ¿Qué diferencia puede deberse a la edad y cuál a la postura?"],
 ["p1295","p097","Distingue las decisiones de encuadre en los retratos de dos ensayistas. ¿Qué fuente consultarías para contrastar sus ideas sobre el Perú?"],
 ["p1296","p224","Localiza dos colores o formas que se repitan en las comparsas. ¿Qué detalles destacan en la máscara y cuáles en el conjunto que desfila?"],
 ["p1299","p109","Compara los retratos de dos escritoras vinculadas al ambiente literario de Lima. Busca una fuente sobre las veladas en las que se leían textos."],
 ["p1303","p281","Observa el orden de los motivos en una tabla pintada de Sarhua y en el diseño kené de un textil. ¿Qué preguntas sobre significado dirigirías a sus creadoras?"],
 ["p1314","p892","Distingue al poeta de su padre con las fechas y los nombres de las fichas. ¿Qué información faltaría si solo tuvieras los retratos?"],
 ["p1315","p1316","Compara hacia dónde se orienta el rostro en ambos retratos. Luego lee un pasaje de cada autor y busca dos maneras de representar una costumbre."],
 ["p1319","p212","Busca un eje en cada fachada y compara los materiales, formas y señales de acceso. ¿Qué sugiere cada edificio sobre la colección que alberga?"],
 ["p1321","p095","Distingue dos generaciones de la familia Palma. Compara el estilo de los retratos y busca qué tipo de narraciones cultivó cada escritor."],
 ["p1322","p1323","Compara las miradas, el gesto de los brazos y los elementos del vestuario. ¿Qué parte del desplazamiento de cada danza no queda registrada en una imagen?"],
 ["p1324","p1322","Contrasta el retrato de un cronista y la escena de danza. ¿Qué documento relaciona su trabajo periodístico con el nombre de la marinera?"],
 ["p1328","p302","Compara un fotograma de entrevista y un autorretrato. ¿Qué decisiones tomó cada persona sobre la forma en que aparece representada?"],
 ["p1513","p1536","El mosaico se conserva en este edificio. ¿Qué te cuenta el detalle sobre el emperador y qué tendrías que averiguar sobre el lugar donde se veía su imagen?"],
 ["p1510","p1527","Localiza la cúpula principal en Estambul y en Florencia. Distingue el perfil exterior de cada una. ¿Qué dibujo pedirías para examinar cómo se sostiene?"],
 ["p1529","p1504","Relaciona la capilla palatina con el retrato del siglo XIX. ¿Qué parte del conjunto arquitectónico y qué elementos de la pintura requieren una datación independiente?"],
 ["p1526","p1519","Elige una columna de Damasco y otra de Córdoba. ¿Cómo cambia la iluminación entre el patio de la primera mezquita y la sala de la segunda?"],
 ["p1519","p1523","Compara el número de niveles y los materiales de los arcos. ¿Qué fecha adicional permitiría ubicar cada obra en la historia de al-Ándalus?"],
 ["p1518","p1555","Reconoce un espacio abierto y un límite construido en cada vista de Granada. ¿Qué relación entre agua, relieve y vegetación investigarías?"],
 ["p1505","p1570","Relaciona el castillo con una figura de la miniatura. ¿Qué parte del trabajo rural queda fuera de estas dos representaciones?"],
 ["p1553","p1511","Compara cómo se ordenan las personas en un libro de horas y en un bordado. ¿Qué dirigen las miradas y los gestos en cada escena?"],
 ["p1575","p1545","Busca una herramienta característica de cada taller. Señala dónde se ve una tarea individual y dónde se aprecia una división del trabajo."],
 ["p1587","p1509","Compara Lübeck desde el aire con una ribera de Brujas. ¿Cuál de las dos fotos escogerías para estudiar puentes y cuál para dibujar una fachada?"],
 ["p1506","p1529","Dibuja el contorno de las torres de las dos catedrales. Busca una diferencia en las ventanas y explica por qué es necesario fechar cada parte."],
 ["p1512","p1516","En estas dos ciudades de intercambio, ¿qué se distingue mejor desde una plaza y qué revela una vista elevada sobre el entorno?"],
 ["p1560","p1572","Estas imágenes pertenecen al mismo atlas. ¿En cuál seguirías un rumbo marítimo y en cuál estudiarías la reputación de un gobernante africano?"],
 ["p1503","p1548","Distingue los elementos verticales del edificio de Tombuctú y los apoyos de los arcos de Kilwa. Sitúa cada ciudad en un mapa del continente."],
 ["p1534","p1542","Dos ciudades recuerdan a dos viajeros. Compara el punto de vista de cada foto. ¿Qué testimonios consultarías para reconstruir sus itinerarios?"],
 ["p1549","p1566","Compara los libros de una biblioteca ilustrada y los del retrato de Erasmo. ¿Qué tipo de relación con el saber sugiere cada imagen?"],
 ["p1551","p1538","¿Cómo se ordenan las líneas y cómo se pasa de una sección a otra en un rollo de seda y en un códice?"],
 ["p1522","p1545","Relaciona un rasgo de la página impresa con una tarea del taller. ¿En qué etapa agregarías una inicial decorada a mano?"],
 ["p1576","p1566","Compara las fechas de los retratos de dos figuras del siglo XVI. ¿Qué detalle de su actividad intelectual representa cada obra?"],
 ["p1543","p1586","Busca el agua en una vista y el espacio urbano en la otra. ¿Qué hechos de la expansión marítima se relacionan con estos lugares y cómo los fecharías?"],
 ["p1592","p1572","Localiza una línea de costa en cada carta. ¿Qué datos de los viajes entre 1492 y 1500 se podrían cotejar con la más reciente?"],
 ["p1595","p1611","Contrasta la fotografía de la excavación y la imagen de la ciudad en el códice. ¿Qué cambia entre mirar un lugar desde la calle y representarlo como un conjunto?"],
 ["p1621","p1611","Identifica escenas, figuras y divisiones del espacio. ¿Qué averiguarías sobre quién encargó cada relato y las copias que llegaron a nuestras manos?"],
 ["p1568","p1613","Una imagen presenta a un autor escribiendo y la otra es la portada de una obra andina. ¿Qué información necesitarías para comparar sus argumentos?"],
 ["p1573","p1613","El manuscrito de Guaman Poma se conserva en Dinamarca. ¿Cómo comprobarías en un catálogo qué documentos sobre el Perú sí están en el archivo de Sevilla?"],
 ["p1610","p1107","Ubica el actual Ecuador en el esquema de rutas y contrástalo con Ingapirca. ¿Qué evidencias de un camino pedirías para situar un tramo con más precisión?"],
 ["p1615","p080","Distingue una huella de ocupación urbana en el Cusco y otra en Vitcos. ¿Qué fuentes necesitarías para relacionarlas con el siglo XVI?"],
 ["p1618","p249","Encuentra juntas entre los bloques del muro cusqueño. ¿Qué aprecias en la fotografía de detalle y qué se reconoce en la vista de la calle?"],
 ["p1599","p1621","Compara una figura aislada con las escenas del lienzo. Consulta las fechas de cada reproducción antes de sacar una conclusión sobre el papel de Malintzin."],
 ["p1578","p1577","El mapa contiene rutas de épocas distintas. Traza solo un tramo compatible con el retorno de la Victoria y averigua en qué año pasó por él."],
 ["p1562","p1505","Ambos lugares están elevados. Distingue cómo se distribuyen sus edificaciones y qué ocupa el espacio situado al pie de cada conjunto."],
 ["p1589","p1575","Busca la fuente de movimiento de la rueda y los gestos manuales de los artesanos. ¿Cómo se combinarían energía hidráulica y trabajo humano en una panadería?"],
 ["p1528","p1506","Ubica los tres portales y la ventana circular de cada catedral. ¿En cuál se parecen más las siluetas de las dos torres?"],
 ["p1569","p1527","El arquitecto y la obra. ¿Qué puntos de referencia harían falta para representar ambos elementos en una sola vista a escala?"],
 ["p1728","p1730","Una vista muestra la fachada al atardecer y otra, de día. Describe qué detalles ves desde la calle. ¿Qué preguntarías a cada comunidad sobre los usos de sus espacios?"],
 ["p1707","p1714","Identifica a quienes participan en el recorrido y a quienes lo observan desde los bordes. ¿Cómo influyen la iluminación y el lugar desde donde se tomó cada foto?"],
 ["p1729","p1726","Distingue el santuario de la imagen que alberga. ¿Qué información buscarías en el informe de reconstrucción y cuál en el registro de la festividad?"],
 ["p1716","p1711","Ubica las torres y las partes del ingreso. ¿En qué fachada puedes examinar superficies pintadas y en cuál relieves en la piedra?"],
 ["p1719","p1715","Compara las entradas y las áreas abiertas ante ellas. ¿Qué te permite identificar una foto panorámica que se pierde en un acercamiento?"],
 ["p1717","p1709","Separa la imagen central de los elementos que la rodean. ¿Qué detalles pertenecen al marco y cuáles forman parte del motivo representado?"],
 ["p1721","p1720","Identifica el punto desde el que se fotografió cada catedral. ¿Qué cambia al incluir parte de la plaza en la vista?"],
 ["p1702","p1712","Compara el contorno, los colores y los bordes de los mantos. ¿Qué efecto produce la iluminación sobre los detalles?"],
 ["p1706","p1723","Observa el tamaño de las figuras humanas y el espacio que rodea al manto. ¿En cuál de las obras puedes reconstruir un recorrido a partir de varias escenas?"],
 ["p1718","p1725","Compara la vista desde la calle con la del patio interior. ¿Cuáles son las líneas que dan sensación de profundidad a cada imagen?"],
 ["p1710","p1719","¿Qué fuente elegirías para estudiar una indumentaria y cuál para describir una fachada? Indica qué datos sobre la vida de las personas requieren otra fuente."],
 ["p1812","p1809","Sigue el recorrido de una pasada en el esquema y busca en el telar la dirección de los hilos tensos. ¿Qué detalle aclara el dibujo que no se distingue bien en la foto?"],
 ["p1804","p1807","¿Qué pieza se mueve en cada instrumento y qué se puede conocer sobre el viento a partir de ese movimiento?"],
 ["p1834","p1837","Compara las cumbres y la cubierta de nieve. ¿Por qué estas fotografías aisladas no permiten ordenar los volcanes por actividad reciente?"],
 ["p1836","p1838","Compara los perfiles de las laderas. ¿Qué evidencias del trabajo del agua buscarías en un recorrido por cada paisaje?"],
 ["p1820","p1841","Observa tamaños de grano y cavidades. ¿Qué rasgos compararías para explicar la textura de dos rocas volcánicas?"],
 ["p1831","p1819","Dibuja la orientación de los granos visibles. ¿En cuál parecen agruparse en bandas y qué proceso pudo intervenir?"],
 ["p1822","p1835","Distingue una muestra pequeña de una pared rocosa. ¿Qué evidencia adicional necesitarías para comparar sus materiales y su historia?"],
 ["p1817","p1812","¿Qué cambios se necesitan para pasar de fibras sueltas a hilos de un telar? Sigue en sentido inverso el recorrido de una hebra."],
 ["p1802","p1804","¿Cómo se aprovecha el giro en un molino y cómo se usa en el instrumento meteorológico? Menciona un dato que no se pueda obtener en una foto."],
 ["p1961","p1959","¿Qué otros espacios además del palacio se necesitaban para representar el poder del rey? Busca indicios del ceremonial en ambos casos."],
 ["p1900","p1904","¿Qué huella del hielo se distingue mejor desde el espacio y cuál desde el fondo de un valle alpino?"],
 ["p1904","p1940","Compara la pendiente de las paredes y el fondo de estos dos valles. ¿Cuál fue ocupado por el mar?"],
 ["p1910","p1917","¿Qué formas del terreno y de las orillas sugieren obras de manejo del agua en los Países Bajos?"],
 ["p1921","p1906","¿En qué se diferencian una estampilla conmemorativa y un retrato al recordar la participación de mujeres en la historia peruana?"],
 ["p1931","p1929","¿Qué permite estudiar el facsímil del acta y qué reconstruye el pintor en la escena de Ayacucho? Busca una diferencia entre ambas fuentes."],
 ["p1934","p1930","Encuentra en cada página los datos de publicación. ¿Cómo distinguirías el tomo de una enciclopedia y un periódico de Lima?"],
 ["p1963","p1938","¿Qué preguntas sobre la educación y la ciudadanía de las mujeres investigarías en los escritos de estas dos autoras?"],
 ["p1923","p1964","¿Qué diferencia de fechas separa estos dos acontecimientos en París? Ubica un elemento que organice la multitud en cada representación."],
 ["p1956","p1924","Observa las huellas de la industria del hierro. ¿Qué conserva la fotografía y qué recurso del pintor destaca el trabajo nocturno?"],
 ["p1932","p1961","Compara los objetos que acompañan a cada gobernante. ¿Qué imagen de la autoridad comunica cada retrato?"],
 ["p1953","p1958","¿De qué forma se reconoce la actuación de las personas esclavizadas en el proceso haitiano? ¿Qué oculta el anuncio de Charleston?"],
 ["p2012","p018","Compara la forma de las dos cajas de madera y sus aberturas. ¿Qué pieza se mueve en la cajita y cómo se produce un golpe en el cajón?"],
 ["p2009","p005","¿En qué se diferencian las aberturas del pututo y la quena? Ubica el lugar por el que el intérprete inicia el sonido en cada caso."],
 ["p2013","p2006","Describe la formación de cada conjunto. ¿Qué detalles permiten separar la función de los instrumentos de viento de la de los tambores?"],
 ["p2004","p2014","En la quijada y la guitarra, ¿qué parte vibra y qué forma tiene? Menciona un gesto posible del intérprete y una característica del sonido que no puedas deducir de la foto."],
 ["p2019","p2016","Rastrea el color, los pliegues de las telas y la posición de los brazos. ¿Qué gesto de las pallas y qué gesto de la comparsa parecen ampliar el espacio que ocupa cada persona?"],
 ["p2015","p1296","Compara el retrato de los tunantes con la escena de la Candelaria. ¿Qué puedes observar mejor en una pose de grupo y qué aporta la imagen de la danza en movimiento?"],
 ["p2008","p250","Busca una zona hundida en la talla y una línea en el mate. ¿Cómo distinguirías el volumen de una escena de los trazos que recorren una superficie curva?"],
 ["p2023","p281","Observa un motivo del unku y otro del diseño kené. ¿Cómo se organizan las repeticiones en cada superficie y qué información de su comunidad o época necesitas para interpretarlas?"],
 ["p2034","p2036","¿Qué cambia en la pose y en la textura del fondo entre el autorretrato fotográfico de Laso y el autorretrato pintado de Castillo?"],
 ["p2041","p2043","Compara las áreas iluminadas de los rostros y la importancia del fondo. ¿Qué preguntas distintas harías al estudiar un retrato fotográfico y su reproducción en un libro?"],
 ["p2032","p1706","Encuentra los niveles de personajes y la posición de la figura principal en las dos pinturas. ¿Cómo ayudan los gestos o las formas del entorno a recorrer cada composición?"],
 ["p2026","p2024","¿Cómo cambia el papel del artesano entre preparar una matriz de madera y accionar una prensa litográfica? Ubica en cada imagen una zona de trabajo que apoye tu explicación."],
 ["p2028","p2022","Compara la malla destinada a imprimir con las huellas del pincel en el pelaje. ¿Qué procedimiento escogerías para repetir una imagen y cuál para variar cada detalle?"],
 ["p2044","p2050","Ubica el borde del teatrín, los apoyos y los hilos. ¿Qué diferencias de altura o de movimiento se podrían lograr con cada tipo de títere?"],
 ["p2045","p2048","¿Qué rasgos permiten reconocer un conejo en la pared y un gesto en el afiche? Compara lo que se comunica con la silueta y lo que añade el color."],
 ["p2046","p2047","Dibuja la ubicación del público en el teatro y en el estadio. ¿Qué cambiarías de la escenografía para que un objeto pueda reconocerse desde los costados?"],
 ["p2054","p2051","¿Qué decisiones de luz te guían hacia los artistas dentro de la sala y qué elementos de la fachada guían al visitante antes de entrar a un teatro?"],
 ["p2052","p2053","En la fachada de Arequipa y en la vista histórica de Tacna, ¿qué detalles se pueden observar a corta distancia y cuáles requieren ver el edificio en conjunto?"],
 ["p2055","p2056","Compara las dos entradas de los teatros de Lima. ¿Cómo harías un afiche con líneas y formas simples que permita distinguirlas a primera vista?"],
 ["p2102","p2108","¿Qué elemento parece servir de referencia en cada cancha? Compara las marcas del piso y explica por qué convendría medir en el campo para decidir una distancia corta."],
 ["p2103","p2117","¿Qué relación hay entre el balón y el defensor en cada jugada? Señala un espacio libre y explica qué información sobre el movimiento falta en las dos fotos."],
 ["p2104","p2118","¿Qué pistas da cada suelo sobre la manera de desplazarse? Localiza una posición de defensa en cada escena y señala un detalle que te ayudó a reconocerla."],
 ["p2110","p2113","¿Qué contacto con el suelo se observa en cada escena? Explica qué parte de la prueba podrías estudiar con otra imagen tomada un instante después."],
 ["p2111","p2202","¿Cómo se reparten el espacio las dos personas al mismo lado de la red? Compara la mesa con la cancha y explica cuándo una pareja podría estorbarse."],
 ["p2112","p2103","Compara la disposición de las ruedas y el espacio alrededor de cada participante. ¿Qué diferencias relacionas con una carrera en pista y con los cambios de dirección de un partido?"],
 ["p2120","p2204","¿Cuál de las fotos muestra la preparación individual de una acción y cuál la cobertura de un equipo? Justifica tu decisión con la posición de dos manos."],
 ["p2200","p2201","¿En qué cambia la relación de la red con los cuerpos en cada cancha? Señala una regla que tendrías que consultar para comprobar si los campos tienen la misma medida."],
 ["p2116","p2200","Encuentra los límites de ambas canchas. ¿En cuál pueden cruzar los jugadores al campo rival durante una jugada normal y qué elemento de la foto te da una pista?"],
 ["p2247","p2250","Compara las líneas que rodean el campo en el Cusco y en Lima. ¿Dónde reconoces una pista de atletismo y qué detalles del borde te ayudan a distinguirla?"],
 ["p2243","p2111","Busca dos jugadores al mismo lado del espacio de juego en cada foto. ¿Hacia dónde se dirige la pelota tras un rebote en la pared y qué función tiene la red en la otra escena?"],
 ["p2241","p2240","Identifica una referencia visual y una sonora para ubicar el balón. ¿Cuál de las dos tendrías que comprobar consultando una fuente además de las fotografías?"],
 ["p2244","p2116","¿En qué imagen puedes ubicar la posición de las jugadoras con respecto al arco durante una acción? Explica qué sí puedes investigar a partir del retrato del equipo."],
 ["p2248","p2247","¿Qué cambia entre la cancha de fútbol de siete en Acho y la del estadio del Cusco? Compara el borde del campo y la forma de las tribunas antes de dibujar ambos recintos."],
 ["p2307","p2313","¿Cómo reconocerías qué imagen es un corte de tejido de mamífero y cuál muestra células de una hoja? Distingue lo observado de lo que aporta cada ficha."],
 ["p2317","p2331","¿Cómo cambia la escala entre los alvéolos y el esquema de membrana? Localiza una superficie de intercambio en cada figura."],
 ["p2348","p2351","¿Qué representa cada eje de la gráfica y qué dato sobre el tiempo sería imposible obtener solo con la foto de cristales de insulina?"],
 ["p2303","p090","¿Qué rasgos visibles te sirven para comparar dos mazorcas? Explica por qué el color no basta para determinar la procedencia de los granos."],
 ["p2340","p2301","¿Cómo se distinguen los restos hallados de las partes reconstruidas en cada representación? Comprueba qué información aporta el pie de imagen."],
 ["p2301","p2319","¿Qué rasgos de un animal extinto puedes comparar en un esqueleto y cuáles requieren otras evidencias para una reconstrucción artística?"],
 ["p2305","p2310","¿Qué diferencias distingues en el perfil de cada pico? Compara el nombre del género con el de la especie y busca la localidad de cada foto."],
 ["p2320","p2312","¿Qué muestra mejor la vista del humedal y qué aporta el acercamiento al ave? Comprueba si ambas fotografías se tomaron en la misma región."],
 ["p2316","p551","¿Qué se observa sobre la forma de la vegetación en dos humedales de altura? ¿Qué datos adicionales hacen falta para comparar el agua que retienen?"],
 ["p2345","p2349","¿En qué se diferencian las fuentes de agua y los puntos de entrega? Diseña una comparación que use el mismo tiempo y volumen inicial."],
 ["p2326","p2325","¿Qué formas se repiten en el perfil de cartón y en la estructura del puente? Distingue una semejanza geométrica de una conclusión sobre su resistencia."],
 ["p2333","p2335","¿Desde dónde entra la luz en cada espacio y qué zonas parecen recibir menos iluminación? Diseña un modo de comprobarlo."],
 ["p2341","p2333","¿Qué interés tiene el tamaño de la abertura al formar una imagen y al iluminar una habitación? Sigue una trayectoria posible de la luz en cada caso."],
 ["p2350","p2346","¿Qué ves mejor en la vista general de Chinchero y qué se distingue mejor desde la plataforma junto a la iglesia?"],
 ["p2350","p010","¿Qué formas adoptan los andenes en Chinchero y en Písac? Dibuja un perfil aproximado y marca las medidas que no se pueden deducir de la foto."],
 ["p2352","p2347","¿Qué señales indican una dirección y cuál identifica un paradero? Compara las palabras, el símbolo y el punto de observación."],
 ["p2405","p059","Sigue con el dedo el canal de agua en cada manglar. ¿Qué semejanzas observas entre Tumbes y los Sundarbans y qué datos necesitarías para comparar sus mareas?"],
 ["p2401","p2408","Examina la distribución de las franjas claras en la Gran Barrera y en Atafu. ¿Dónde se reconoce una laguna rodeada por un anillo de arrecife?"],
 ["p2411","p2422","Compara las laderas y la forma de la superficie de agua en Fiordland. ¿Cómo verificarías en un mapa cuál tiene conexión directa con el mar?"],
 ["p2422","p064","Busca el punto donde cada ladera se junta con el lago. ¿Qué huellas del relieve podrían orientar una investigación sobre la acción de antiguos glaciares en Nueva Zelanda y Áncash?"],
 ["p2416","p2421","Compara los perfiles de Uluru y el Fuji. ¿Qué rasgos del relieve permiten diferenciarlos y por qué la altura aparente de estas vistas puede engañar?"],
 ["p2417","p2423","Ubica las embarcaciones y la línea del horizonte. ¿Cómo distinguirías un estrecho y un área portuaria con ayuda de una carta náutica?"],
 ["p2407","p2405","Observa la distribución de las plantas y del agua. ¿En cuál ves hileras de cultivo y qué indicio permite reconocer una intervención humana?"],
 ["p2400","p2526","Sigue los elementos de metal en cada puente. ¿En qué lugares descansa la estructura y qué datos harían falta para comparar la longitud de ambos?"],
 ["p2403","p339","Compara el entorno de la locomotora en el anuncio europeo y el del Ferrocarril Central Andino. ¿Qué dificultades de cada recorrido podrías investigar en los registros de viaje?"],
 ["p2410","p2414","Estos retratos identifican a dos inventores. ¿Qué pruebas adicionales se necesitarían para explicar los aportes de Edison y Tesla a la distribución eléctrica?"],
 ["p2415","p2410","Compara el encuadre y la pose de Bell y Edison. ¿Qué aportaría un catálogo de patentes a una exposición que solo muestra estos dos retratos?"],
 ["p2412","p2419","En Suez y Panamá coinciden el agua y grandes obras de ingeniería. ¿En qué imagen identificas un puente y en cuál reconoces las cámaras de una esclusa?"],
 ["p2418","p2455","Busca cómo París y Barcelona presentaron sus exposiciones universales. ¿Qué elementos ocupan el centro y qué mensaje pudieron transmitir al público de cada ciudad?"],
 ["p2404","p2502","Compara el Palacio de Cristal reconstruido en Sydenham con el Palacio de la Exposición de Lima. ¿Qué diferencias encuentras en el volumen y las aberturas de cada edificio?"],
 ["p2420","p2430","Un antiguo centro de recepción y una muestra conmemorativa documentan migraciones distintas. ¿Qué fuente consultarías para conocer el lugar de origen de las personas que llegaron?"],
 ["p2424","p2443","El grabado representa una comitiva y el retrato muestra al emperador Meiji. ¿Cómo cambia la manera de comunicar autoridad entre una escena pública y una pose individual?"],
 ["p2429","p2474","Observa el desfile en Argentina y la calle limeña fotografiada en 1905. ¿Qué indicio de pertenencia colectiva buscarías en cada imagen y qué datos pedirías para fecharlo?"],
 ["p2430","p2439","Una exposición recuerda la migración china y una foto familiar se vincula a la comunidad nikkei. ¿Cómo cambia la historia al pasar de un acto público a un ámbito familiar?"],
 ["p2432","p2433","Compara los retratos de Marie Curie y Emmeline Pankhurst. ¿Qué documentos permitirían reconocer a otras personas que participaron en los proyectos de cada una?"],
 ["p2467","p2433","Busca en ambas fichas el país donde se organizó la campaña. ¿Qué fuentes usarías para averiguar si el derecho a votar y a postular se obtuvo el mismo año?"],
 ["p2467","p887","Kate Sheppard y María Jesús Alvarado impulsaron reivindicaciones en países distintos. ¿Qué fechas y qué documentos permitirían comparar los alcances de sus propuestas?"],
 ["p2442","p2403","Un retrato empresarial y una fotografía promocional de un tren destacan aspectos distintos de la industria. ¿En qué archivo buscarías las jornadas y los salarios de los trabajadores?"],
 ["p2445","p2461","Un retrato identifica a Henry Dunant y una fotografía muestra una sala durante la pandemia de 1918. ¿Cómo comprobarías sus fechas antes de intentar relacionarlas?"],
 ["p2448","p2443","Compara los retratos de Sun Yat-sen y del emperador Meiji. ¿Qué dato externo a la imagen te permite distinguir una presidencia provisional de una monarquía?"],
 ["p2450","p2453","Una ilustración representa la Conferencia de Berlín y una portada identifica el Tratado de Versalles. ¿Qué información adicional necesitas para conocer a los firmantes de cada acuerdo?"],
 ["p2508","p895","En los retratos de Francisca Zubiaga y Agustín Gamarra, ¿cómo se presenta a cada personaje y qué otra fuente consultarías para averiguar su participación política?"],
 ["p2520","p895","Lee los años y los cargos de Santa Cruz y Gamarra. ¿Por qué la semejanza de dos retratos de autoridad no demuestra que sus proyectos políticos coincidieran?"],
 ["p2500","p627","Relaciona las aves guaneras y los depósitos que se acumulan en las islas. ¿Qué datos faltan para estimar cuánto tiempo tomó formar una capa de guano?"],
 ["p2510","p2511","Sigue el contorno de la costa en la vista y en el mapa de las islas Chincha. ¿Cuál muestra mejor la ubicación relativa de las tres islas y cuál la actividad de los barcos?"],
 ["p2514","p2526","Las dos fotografías se relacionan con Arequipa. ¿Por qué tendrías que comprobar las fechas antes de presentar el puente como parte de la reconstrucción tras el sismo?"],
 ["p2528","p2470","Busca los rieles en ambas imágenes de Lima. ¿Qué documentos permitirían saber qué líneas las recorrieron y cuándo cambió la forma de tracción?"],
 ["p2475","p2470","Compara la estación de Desamparados y la vista del tranvía. ¿Qué indicio visual y qué itinerario ayudarían a diferenciar el transporte urbano de los viajes interurbanos?"],
 ["p2507","p2519","Las cartas de Carmela Carvajal y Miguel Grau ayudan a comprender sus experiencias. ¿Qué dato sobre remitente y destinatario no podrías deducir de estos retratos?"],
 ["p2513","p2471","El retrato de Fitzcarrald y la Casa de Fierro evocan el auge del caucho. ¿Qué evidencia adicional buscarías para conocer la experiencia de las comunidades que trabajaron en la extracción?"],
 ["p2444","p2471","Una imagen muestra la obtención del látex en Tailandia y otra un edificio de Iquitos. ¿Qué documentación necesitarías para estudiar la producción amazónica sin confundir las dos regiones?"],
 ["p2481","p125","Compara los retratos de Manuel Atanasio Fuentes y Manuel González Prada. ¿Cómo investigarías la imagen de Lima que cada autor presentó en sus escritos?"],
 ["p2463","p2477","Identifica los cargos y años de Manuel Candamo y Eduardo López de Romaña. ¿Qué información falta para explicar el traspaso de gobierno entre ambos?"],
 ["p2465","p2472","Busca las fechas de los gobiernos de José Pardo y de Guillermo Billinghurst. ¿Qué fuentes servirían para comparar sus políticas educativas o sus relaciones con los trabajadores?"],
 ["p2468","p887","Una escultura de Juana Alarco y un retrato de María Jesús Alvarado recuerdan acciones sociales diferentes. ¿Qué institución o texto buscarías para explicar sus aportes?"],
 ["p2521","p2472","Observa las fechas de las presidencias de Augusto B. Leguía y Guillermo Billinghurst. ¿Qué cambio de poder se omitiría si se ordenaran los retratos solo por el año de nacimiento?"],
 ["p2506","p2403","Un aviador y un anuncio ferroviario evocan dos medios de transporte. ¿Qué diferencia hay entre documentar un viaje excepcional y comprobar la existencia de un servicio regular?"],
 ["p2705","p2706","¿En qué imagen se ve mejor a quienes hacen música y en cuál destaca más el gesto del personaje central? Usa una superposición y un cambio de tamaño para defender tu lectura."],
 ["p2714","p2713","¿Qué puedes averiguar sobre la mirada y sobre el paso en cada encuadre? Explica por qué escogerías una foto distinta para ilustrar cada aspecto de la marinera."],
 ["p2708","p2710","¿Dónde se ve un ave sobre la cabeza y dónde se extiende por el cuerpo? Compara cómo se dibujan las plumas y cómo se agrupan los danzantes en las dos estampas."],
 ["p2619","p2625","¿Qué dos líneas del paseo y qué dos de la estación se acercan en la imagen aunque sean paralelas en el suelo? Indica cuál sería su punto de fuga aproximado en cada vista."],
 ["p2707","p2019","¿Qué elementos llevan en alto los personajes en cada imagen? Identifica una semejanza visual y un dato que aún falte para relacionar la acuarela con la fiesta de Corongo."],
 ["p2701","p224","¿Cómo se representan los personajes con máscara en el dibujo y en la fotografía? Anota qué evidencia necesitarías antes de proponer un vínculo histórico entre estas dos tradiciones."],
 ["p2704","p2711","¿Cómo separa el dibujante la pareja de adelante de las personas del fondo? Compara la diferencia de tamaños, el contacto de las manos y la ubicación de los edificios."],
 ["p2613","p2015","¿Qué parte del gesto está pintada en la máscara y qué parte depende de la postura de la persona? Señala dos diferencias en el vestuario de cada danza."],
 ["p2702","p2712","¿Dónde se repite el sombrero y dónde se convierte en una forma dominante? Explica cómo cambia el recorrido de tu mirada entre una fotografía y la otra."],
 ["p2700","p1322","¿Qué distancia parece separar a las parejas en cada instante de la marinera? Señala la posición de los brazos y la mirada antes de imaginar el paso siguiente."],
 ["p2657","p2054","¿Qué estructuras se distinguen gracias a la luz? Elige una fuente de iluminación de cada escena y predice qué silueta dejaría de verse si se apagara."],
 ["p2652","p2646","¿Qué indican el gesto de una mano y la dirección de la cabeza en cada foto? Describe una decisión de los intérpretes y otra de quien hizo el retrato."],
 ["p2624","p2026","¿Qué superficies deben quedar altas para imprimir las ramas de un árbol en negro? Relaciona los huecos de la matriz que ves tallar con las partes sin tinta de la estampa."],
 ["p2611","p2051","¿Cómo reconocerías la entrada de cada espacio cultural sin leer un letrero? Busca pistas en la transparencia de las paredes, los caminos de acceso y el tamaño de las puertas."],
 ["p2676","p1723","¿Qué figura enmarca el cortinaje en cada pintura? Traza con la mirada el eje central y explica cómo una mesa o un manto cambian la forma del conjunto."],
 ["p2620","p2606","¿Qué elementos de la piedra tallada enmarcan cada entrada? Localiza un relieve repetido y una diferencia entre el ingreso de la casa y el del templo."],
 ["p2617","p222","¿En qué encuadre puedes contar mejor los balcones y en cuál distingues mejor los adornos del ingreso? Explica por qué dos fotografías de la misma casa dan información distinta."],
 ["p2618","p1711","¿Qué ocupa el primer plano en cada plaza? Compara la altura aparente del monumento de Lima y las torres de la iglesia del Cusco con los edificios vecinos."],
 ["p2661","p299","¿Qué elementos del encuadre y de la ropa dirigen la atención hacia cada rostro? Explica qué documentos buscarías para saber a qué se dedicaba cada artista."],
 ["p2622","p2609","Al ampliar ambos cuadros, ¿dónde predominan puntos separados y dónde aparecen pinceladas alargadas? Retrocede un nivel de zoom y describe qué cambia en los colores."],
 ["p2664","p2032","¿Cómo se organiza el grupo de personajes en torno a la Virgen en cada pintura? Señala qué gestos o contrastes de luz te conducen al centro de la escena."],
 ["p2705","p2012","¿Con qué rasgos reconocerías la cajita en la acuarela de Fierro? Usa la foto actual para identificar dos partes del instrumento y explica qué detalle cuesta confirmar en el dibujo."],
 ["p1322","p262","¿Quién sostiene el sombrero y hacia dónde lo orienta en cada baile? Compara la distancia entre las dos personas sin atribuir ese gesto a todos los momentos de la danza."],
 ["p296","p2676","¿Cómo distribuyen Montero y Zapata a los personajes que rodean el centro de la escena? Sigue dos miradas y observa qué objeto o figura recibe más luz."],
 ["p1920","p1906","¿En qué mano y a qué altura aparece un papel en cada retrato? Explica qué relación propones entre ese objeto y el papel de ambos personajes durante la Independencia."],
 ["p2474","p2439","¿Cuánto espacio ocupan la calle y los retratados en cada toma? Elige un rasgo de la vida pública y otro de la celebración familiar que puedas describir sin inferir la nacionalidad por la apariencia."],
 ["p2471","p2502","¿Cómo se repiten en cada piso las columnas y los huecos? Describe qué ves de las esquinas y qué tendrías que investigar para identificar los materiales en una fotografía antigua."],
 ["p2475","p255","¿Qué cambia alrededor del reloj en ambas imágenes de Desamparados? Distingue una permanencia arquitectónica y un indicio del nuevo uso cultural del edificio."],
 ["p1711","p229","¿Cómo se relacionan las dos torres con el ingreso principal de cada iglesia? Compara la altura y la densidad de adornos de las portadas que dan a la plaza del Cusco."],
 ["p234","p1725","¿Qué elemento organiza la vista de cada patio? Señala una columna de la galería que quede parcialmente cubierta por un objeto más próximo al punto de observación."],
 ["p2526","p2528","¿En qué puente ves más triángulos y en cuál destacan los arcos? Traza la dirección del cruce y describe cómo se relaciona cada estructura con sus dos márgenes."],
 ["p2468","p1916","¿Qué aporta la posición de las manos al homenaje a Juana Alarco? Contrasta el recorte de ambos bustos y busca otro detalle que oriente tu interpretación de cada personaje."],
 ["p2053","p2055","¿Qué camino seguirías para entrar a cada teatro desde la calle? Compara la presencia de la plaza, la orientación de las puertas y la esquina con dos fachadas."],
 ["p1323","p2646","¿Cómo prolongan los brazos la dirección del rostro en el huaylarsh y en el retrato de Graham? Prueba a definir la energía de cada gesto con un verbo y una evidencia visual."],
 ["p2054","p2045","¿En cuál de las escenas se distingue mejor el recorrido de los haces de luz y en cuál aparece una silueta en la pared? Imagina qué sucede al mover la fuente luminosa."],
 ["p2047","p2657","¿Dónde situarías al público en cada espectáculo? Señala qué se reconoce por la vista panorámica del estadio y qué por la luz del armazón de Globe."],
 ["p2008","p2052","¿Qué parte de la talla de Huamanga proyecta una sombra sobre otra figura? Busca un efecto semejante en el relieve de sillar y explica cómo comprobarías las dimensiones reales."],
 ["p213","p215","¿Qué motivos se reconocen por el color y cuáles por el relieve? Compara los encuadres antes de formular una hipótesis sobre el tamaño de las dos huacas de La Libertad."],
 ["p1279","p1319","¿Cómo anuncian su función estas dos fachadas de museo? Señala un indicio de acceso y otro de lo que el visitante podría esperar encontrar al ingresar."],
 ["p1322","p2714","¿Cómo cambia el diálogo de los bailarines cuando el encuadre se acerca a los rostros? Distingue una pista sobre quién toma la iniciativa y una pregunta que solo resolvería el movimiento."],
 ["p027","p2609","¿En qué partes del nevado y del puerto cuesta distinguir el límite entre el objeto y el cielo? Dibuja una versión de cada vista usando bordes definidos y bordes difusos."],
 ["p363","p2609","¿Cómo aparecen los reflejos en las dos superficies de agua? Escoge dos zonas de la foto para dejar el papel en blanco y explica en qué se parece tu decisión a las pinceladas claras del cuadro."],
 ["p2041","p2646","¿Qué lado de cada rostro está más iluminado? Reduce cada retrato a dos tonos y reserva una pequeña zona blanca para el punto que quieras destacar."],
 ["p2024","p2624","¿Qué ocurriría en el linograbado si el papel cambiara de posición entre dos pasadas de color? Ubica en la fotografía de la prensa dónde podría alinearse la hoja."],
 ["p2052","p2620","¿Qué franjas de la talla podrían inspirar las curvas de una letra? Elige una moldura en cada edificio y compara la alternancia de relieves y espacios lisos."],
 ["p2632","p2628","¿Qué cambia en la composición al pasar de una fila de objetos a un solo recipiente con un ramo? Indica cómo se reparte el espacio vacío y dónde cae la luz en cada caso."],
 ["p296","p2643","¿Por dónde parece entrar la luz y qué zona de cada reunión queda destacada? Sigue la dirección de una mirada que coincida con ese recorrido y otra que lo interrumpa."],
 ["p676","p2627","Si solo tuvieras blanco, gris y negro, ¿qué dos detalles del plumaje del ave y cuáles del abanico dejarías en blanco? Señala un tono intermedio que dé volumen en cada foto."],
 ["p003","p2652","¿Qué partes de cada cuerpo aparecen separadas del piso? Describe el instante de suspensión y explica qué información del inicio y del final del paso queda fuera de las imágenes."],
 ["p277","p2632","Busca una boca y una base de recipiente en ambas imágenes. ¿Qué trazo adicional habría que dibujar para reconocer la parte figurativa de la pieza de Chulucanas?"],
 ["p055","p2655","¿Qué áreas oscuras mantienen visible el borde del agua en cada imagen? Representa la laguna y el reflejo de la embarcación usando tres niveles de claridad."],
 ["p2629","p2341","¿Dónde se ubica el elemento que deja pasar la luz en cada cámara? Distingue el espacio de proyección y la pieza en que se podría conservar una imagen."],
 ["p2634","p2474","¿Qué proporción de la vista ocupa una sola persona? Elige una pregunta sobre un oficio y otra sobre la calle que podrías investigar al contrastar las dos escenas urbanas."],
 ["p2627","p2643","¿En cuál de las escenas ilumina la luz un rostro desde abajo? Encuentra un borde iluminado y otro en sombra que indiquen la dirección de la luz en la pintura y en la foto."],
 ["p2647","p2632","¿Qué pistas ayudan a reconocer un objeto cuando se distinguen bien sus bordes y cuando estos se superponen con letras y otros planos? Describe una superficie de apoyo en cada obra."],
 ["p2666","p2609","¿Qué formas se repiten en las casas de Schiele y en el puerto de Monet? Compara el uso de los bordes para separar las construcciones del resto del paisaje."],
 ["p2669","p2706","¿Dónde se juntan varias figuras en pocos centímetros de papel o lienzo? Compara hacia dónde se mueven y cuánto del camino o la calle hicieron visible Goya y Fierro."],
 ["p2641","p2032","¿Qué tamaño tiene la figura central respecto de las laterales en cada obra? Busca dos maneras de orientar la atención hacia el centro mediante color y dirección de las miradas."],
 ["p2640","p2638","¿En qué imagen la luz parece atravesar el material y en cuál se refleja en las piezas? Recorre el contorno de un rostro para ver cómo se unen los fragmentos."],
 ["p2637","p2629","¿Qué material se observa en la mano y qué componente se distingue en la cámara? Ubica en qué etapa del registro fotográfico tendría un papel cada objeto."],
 ["p2626","p2047","¿Desde qué parte del espacio se tomó cada fotografía? Explica cómo el punto de observación permite incluir al público en primer plano o abarcar el escenario de una sola mirada."],
 ["p2635","p1296","¿Qué zonas del atuendo aumentan la altura aparente de cada figura? Compara la información del diseño dibujado y la de la fotografía sin equiparar las dos tradiciones."],
 ["p2600","p215","¿Qué luces y sombras hacen visible el volumen de los relieves? Distingue una semejanza de forma de una diferencia de material, función o permanencia en el tiempo."],
 ["p2644","p2668","¿Qué papel cumple el tocado de la emperatriz frente a la banda de color del rey? Busca indicios de rango social y describe cómo se sitúa el rostro dentro de cada composición."],
 ["p2658","p2034","¿En qué imagen un gesto o un objeto insinúa el oficio de la persona? Explica qué aporta la inscripción dibujada y qué información necesitarías de la ficha del retrato fotográfico."],
 ["p2667","p1916","¿Cómo cambia el homenaje a una persona cuando se incluye el cuerpo entero o solo el busto? Localiza un objeto y un gesto que podrían tener sentido para la comunidad."],
 ["p2655","p2609","Compara el límite entre la embarcación y el agua en ambas imágenes. ¿Cómo sugieren profundidad la sombra, el reflejo y la intensidad de los tonos?"],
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

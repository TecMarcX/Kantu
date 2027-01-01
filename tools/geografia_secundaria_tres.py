"""Cartografía escolar para las actividades de tercer grado de secundaria.
Contornos simplificados y recortados de Natural Earth a escala 1:110 millones.
Datos de dominio público, sin valor de deslinde territorial. Norte hacia arriba.
https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/
https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/
"""
from figures import SVG as Lienzo, ink as tinta, white as blanco, gray as gris, blue as azul, mint as verde, violet as morado
from geografia_secundaria_dos import _encabezado as titulo, _barras as barras, _fichas as tarjetas, _tramos as franjas, _cuadros as cuadros

contorno_peru = (
    'M208 108 L201 107 L199 109 L192 110 L182 116 L182 120 L180 123 L180 128 L175 130 L175 134 L173 136 L177 144 L181 149 L180 152 L185 153 L189 158 L196 158 L203 153 L203 166 L207 167 L212 165 L219 179 L217 182 L217 188 L217 196 L213 200 L215 203 L213 206 L216 213 L211 223 L209 227 L204 229 L196 224 L195 221 L178 212 L162 203 L155 197 L152 190 L153 188 L146 176 L137 160 L129 143 L126 139 L123 133 L116 127 L110 124 L113 120 L109 112 L111 106 L118 100 L119 104 L117 106 L117 109 L121 108 L124 109 L128 114 L133 110 L134 104 L140 97 L150 93 L159 84 L162 79 L161 72 L163 71 L169 75 L172 79 L176 82 L181 91 L187 92 L192 89 L195 91 L200 90 L207 94 L201 103 L204 103 L208 108 Z',
)

costa_europea = (
    'M255 234 L99 234 L102 229 L103 226 L105 226 L107 228 L110 228 L114 229 L115 229 L119 226 L122 226 L125 224 L128 223 L134 222 L139 221 L141 222 L144 220 L148 220 L149 221 L151 221 L155 219 L158 220 L157 222 L160 220 L161 221 L159 223 L159 225 L160 227 L160 230 L157 233 L158 234 L244 234 L245 231 L245 228 L246 226 L244 224 L246 222 L244 223 L241 222 L238 224 L233 225 L231 222 L227 222 L226 224 L224 225 L220 222 L217 222 L215 218 L212 215 L214 212 L212 210 L216 206 L221 205 L222 202 L229 203 L233 200 L237 198 L242 198 L248 201 L253 203 L255 203 L255 189 L254 188 L250 187 L247 184 L250 183 L253 180 L251 178 L255 176 L255 175 L253 176 L250 176 L248 178 L245 178 L242 179 L242 182 L244 183 L247 183 L246 185 L243 185 L238 188 L236 187 L237 185 L233 184 L234 183 L237 181 L236 180 L231 179 L230 178 L227 178 L226 181 L223 184 L224 185 L222 186 L221 186 L220 191 L218 193 L217 196 L218 198 L218 200 L221 202 L221 203 L217 203 L215 204 L212 207 L211 205 L211 204 L209 204 L208 203 L203 204 L206 207 L204 208 L202 208 L200 205 L200 206 L200 209 L202 211 L201 212 L203 214 L204 215 L205 218 L201 217 L202 219 L200 219 L202 223 L199 223 L196 221 L195 218 L195 215 L193 213 L192 210 L191 209 L191 208 L189 206 L188 204 L189 201 L189 200 L189 199 L188 199 L187 197 L186 196 L182 195 L180 193 L177 192 L174 189 L175 188 L174 186 L173 185 L171 184 L170 186 L169 185 L169 183 L170 183 L167 182 L165 183 L165 186 L164 187 L166 189 L169 191 L171 195 L174 199 L177 199 L178 200 L177 201 L180 202 L182 203 L185 206 L186 207 L185 208 L183 206 L180 205 L179 208 L181 210 L181 212 L179 213 L178 216 L176 217 L176 215 L177 213 L178 212 L176 209 L175 207 L174 207 L173 205 L171 204 L169 202 L167 202 L164 200 L161 197 L159 194 L157 190 L156 189 L153 188 L151 189 L149 191 L148 191 L145 193 L138 192 L133 194 L133 196 L133 199 L130 202 L126 203 L125 204 L123 207 L122 210 L123 213 L121 215 L120 218 L118 219 L116 222 L111 222 L108 222 L106 224 L105 225 L103 225 L102 224 L101 221 L97 220 L96 221 L94 221 L93 221 L93 218 L93 215 L91 215 L90 213 L91 210 L92 208 L92 207 L93 204 L93 202 L92 201 L92 199 L92 196 L91 194 L96 191 L100 192 L104 191 L108 192 L111 192 L116 192 L118 189 L119 181 L115 176 L113 174 L108 172 L107 169 L112 168 L117 169 L116 164 L119 166 L127 162 L128 159 L131 158 L134 157 L136 156 L139 149 L143 147 L146 147 L147 146 L150 146 L150 147 L153 145 L152 143 L152 141 L150 138 L150 134 L151 133 L152 131 L155 131 L156 130 L159 129 L159 131 L158 132 L158 133 L160 134 L159 136 L158 135 L156 139 L157 141 L157 142 L160 143 L160 145 L163 144 L165 143 L169 145 L171 146 L173 145 L178 143 L183 141 L186 142 L186 143 L190 143 L190 141 L195 140 L194 136 L195 133 L196 130 L199 128 L202 132 L205 132 L205 128 L206 126 L205 126 L202 125 L202 122 L206 121 L211 120 L214 121 L218 121 L222 118 L218 116 L212 117 L206 118 L201 119 L199 117 L195 115 L196 111 L194 107 L196 104 L199 101 L207 97 L209 96 L209 94 L204 92 L198 93 L195 96 L195 99 L190 102 L183 106 L181 112 L183 116 L187 118 L184 123 L180 124 L179 132 L177 136 L173 135 L171 139 L167 139 L166 135 L163 130 L160 123 L158 121 L151 126 L147 127 L142 125 L141 120 L140 110 L143 107 L152 103 L159 98 L165 92 L173 84 L179 80 L188 75 L195 73 L201 73 L206 69 L212 70 L219 69 L229 72 L225 73 L229 76 L232 74 L238 77 L247 78 L255 81 L255 91 L253 92 L238 88 L236 89 L241 92 L242 99 L246 100 L249 101 L249 99 L247 97 L249 96 L255 98 Z',
    'M113 124 L109 129 L112 129 L116 129 L115 132 L112 136 L116 137 L119 142 L121 143 L123 148 L124 150 L129 151 L128 154 L126 155 L128 157 L125 159 L120 159 L114 161 L113 160 L111 162 L107 161 L105 163 L103 162 L108 158 L111 157 L106 156 L105 154 L108 153 L107 150 L107 147 L112 148 L113 145 L110 142 L106 142 L106 140 L107 138 L106 137 L104 139 L104 135 L102 133 L103 128 L106 124 L108 125 L113 124 Z',
    'M100 153 L94 155 L89 155 L92 150 L90 146 L94 142 L97 140 L100 140 L104 143 L102 146 L102 149 L100 153 Z',
    'M203 227 L205 228 L208 228 L210 228 L210 229 L212 228 L212 230 L207 230 L207 229 L203 228 L203 227 Z',
    'M176 215 L174 219 L175 220 L174 222 L172 221 L170 220 L165 218 L166 216 L170 216 L173 216 L176 215 Z',
    'M240 227 L238 229 L238 230 L235 232 L233 231 L232 229 L234 229 L235 228 L237 228 L240 227 Z',
    'M154 202 L156 205 L156 211 L154 211 L153 212 L151 211 L151 206 L151 203 L152 203 L154 202 Z',
    'M155 198 L154 201 L153 200 L152 197 L153 196 L155 194 L155 198 Z',
    'M166 138 L164 142 L160 139 L160 137 L165 136 L166 138 Z',
)

sitios = {
    10: ('Mar frío · costa de Áncash', -79.1, -9.1, '20 a 24 t por viaje', 'Captura y esfuerzo', 'Ejemplo · el total baja con menos viajes'),
    11: ('Los Manglares de Tumbes', -80.3, -3.4, '408 conchas negras', 'Una intervención de 2026', 'Una operación no mide toda la extracción'),
    12: ('Lomas de Lachay · Lima', -77.37, -11.36, '40 a 35 de 50 celdas', 'Dos épocas húmedas', 'Comparar la misma estación · ejemplo'),
    13: ('Bosque de Pómac · Lambayeque', -79.76, -6.47, '63 de 90 ha', '70 % de lo intervenido', 'Seguimiento ficticio tras la época seca'),
    14: ('Bosque tropical del Pacífico', -80.23, -3.83, 'Tumbes', 'Parches y conexiones', 'A igual área, comparar continuidad'),
    15: ('Vertiente occidental andina', -72.1, -15.7, '40 % de 30 ha', '20 % de 80 ha', 'Ejemplo · 12 ha frente a 16 ha expuestas'),
    16: ('Puna · ejemplo altoandino', -71.2, -15.3, 'Bofedales', 'Agua y pastoreo', 'Comparar métodos de inventario'),
    17: ('Páramo del norte · Piura', -79.5, -5.0, 'Cabeceras húmedas', 'Suelo y regulación hídrica', 'Las decisiones alcanzan al valle'),
    18: ('Selva alta · Alto Mayo', -77.5, -5.8, 'Bosques de montaña', 'Rutas de acopio', 'Dos redes · transporte y hábitat'),
    19: ('Selva baja · cuenca del Manu', -71.35, -12.25, 'Ríos y terrazas', 'Creciente y vaciante', 'Programar servicios por temporada'),
    20: ('Pampas del Heath · Madre de Dios', -68.83, -12.9, 'Sabana húmeda', 'Palmeras dispersas', 'Una superficie abierta puede ser natural'),
    22: ('Países Bajos · Kinderdijk', 4.64, 51.88, 'Pólderes', 'Diques y drenaje', 'Compartir los costos del mantenimiento'),
    23: ('Wadden · costa del mar del Norte', 8.48, 54.6, 'Bancos intermareales', 'Tres países costeros', 'Comparar imágenes de la misma marea'),
    24: ('Geiranger · Noruega', 7.20, 62.1, 'Valle glaciar', 'Transporte entre orillas', 'El tiempo total incluye la espera'),
    25: ('Laponia · norte de Suecia', 17.7, 67.2, 'Pastoreo estacional', 'Movilidad y territorio', 'Una imagen no cubre el ciclo anual'),
    26: ('Róterdam · Países Bajos', 4.47, 51.92, 'Puerto y terminales', 'Rin y mar del Norte', 'Conexiones fluviales y terrestres'),
    27: ('Alpes · líneas del Albula y Bernina', 9.9, 46.5, '21,5 frente a 8,5', 'Puentes y viaductos', 'Promedios por cada 10 km de vía'),
    28: ('Delta del Danubio · Rumanía', 29.3, 45.1, 'Mar Negro', 'Lagos y marismas', 'Río abajo desde Budapest'),
    29: ('Venecia · Italia', 12.33, 45.43, 'Laguna del Adriático', 'Movilidad por canales', 'Comparar demanda y capacidad por hora'),
    30: ('Doñana · Andalucía', -6.45, 37.0, 'Estuario atlántico', 'Marismas y lagunas', 'Mejía se ubica en la costa del Pacífico'),
    31: ('Alto Duero · Portugal', -7.5, 41.1, 'Viñedos en laderas', 'Un paisaje cultural', 'Identificar quién conserva las terrazas'),
    34: ('Chincha · Ica', -76.13, -13.42, '21 estructuras', 'Inspección de la ANA', 'Captación, distribución y medición'),
    35: ('Pimentel · Lambayeque', -79.93, -6.83, 'Dos puntos de estudio', 'Monitoreo de la ANA', 'Consultar el informe de resultados'),
    41: ('Carania · cuenca del río Cañete', -75.87, -12.34, '3 500 m de cercos', '5 ha de revegetación', 'Metas anunciadas, no avances medidos'),
    46: ('Tiabaya · Arequipa', -71.59, -16.45, 'Ceniza y lahares', 'Distintos mecanismos', 'Revisar un mapa oficial por fenómeno'),
    47: ('Cordillera Blanca · Áncash', -77.5, -9.35, 'Cuatro quebradas', 'Monitoreo y comunicación', 'El aviso debe llegar y entenderse'),
}


def ubicar(lamina, numero):
    """Un punto de referencia aproximado. No representa la extensión del área."""
    nombre, longitud, latitud, tema, relacion, pie = sitios[numero]
    europa = 21 <= numero <= 31
    lamina.box(48, 58, 238, 180, '#d6efff', 12)
    for poligono in (costa_europea if europa else contorno_peru):
        lamina.path(poligono, '#accfa1', '#356b60', 1.2)
    if europa:
        x, y = 82 + (longitud + 12)*3.4, 65 + (72-latitud)*4.45
    else:
        x, y = 95 + (longitud+83)*8.65, 62 + (1-latitud)*8.65
    lamina.dot(x,y,7.8,'#ab3518',blanco,2.4)
    lamina.text(67,87,'N',17,tinta)
    lamina.arrow(67,134,67,97,tinta,2.5)
    titulo(lamina,nombre)
    lamina.text(482,88,'Europa' if europa else 'Perú',22,gris)
    lamina.text(482,135,tema,27,azul,w=363)
    lamina.text(482,174,relacion,22,verde,w=369)
    lamina.text(482,221,'Ubicación aproximada',18,gris)
    lamina.cap(pie)


def matriz(lamina,nombre,columnas,filas,pie):
    titulo(lamina,nombre)
    ancho=444/len(columnas)
    alto=134/len(filas)
    for n,valor in enumerate(columnas):
        lamina.text(226+ancho*(n+.5),87,valor,20,gris,w=ancho-12)
    for i,(etiqueta,datos) in enumerate(filas):
        y=96+alto*(i+.5)
        lamina.text(205,y+7,etiqueta,21,tinta,w=156,align='end')
        for n,valor in enumerate(datos):
            x=226+ancho*(n+.5)
            lamina.box(x-ancho/2+3,y-alto/2+2,ancho-6,alto-4,('#e6effe','#daf4e6','#f0e7fc')[n],7)
            lamina.text(x,y+7,valor,22,(azul,verde,morado)[n],w=ancho-14)
    lamina.cap(pie)


def geografia_tres(clave):
    numero=int(clave)
    hoja=Lienzo((numero-1)%5)
    hoja.box(19,12,682,235,blanco,18)
    if numero in sitios:
        ubicar(hoja,numero)
    elif numero==1:
        titulo(hoja,'Dos cuadrículas UTM · coordenadas este (m)')
        for i,(rotulo,a,b) in enumerate([('Calipuy · 17 sur','792 000','796 000'),('Mejía · 19 sur','190 500','195 000')]):
            x=197+324*i
            hoja.text(x,85,rotulo,21,tinta)
            for j in range(3):
                hoja.line(x-94,110+j*37,x+94,110+j*37,'#a9becc',2)
                hoja.line(x-88+j*88,101,x-88+j*88,193,'#a9becc',2)
            hoja.arrow(x-88,147,x+88,147,azul,4)
            hoja.text(x-88,220,a,20,tinta)
            hoja.text(x+88,220,b,20,tinta)
        hoja.cap('Zonas distintas · referencias independientes')
    elif numero==2:
        titulo(hoja,'Ampliación uniforme · escala gráfica y segmento medido')
        for i,ancho in enumerate((435,217.5)):
            y=91+84*i
            hoja.text(93,y+7,['Original','Mitad'][i],19,gris)
            for n in range(3):
                hoja.box(154+ancho*n/3,y-10,ancho/3,20,[azul,morado,azul][n],0)
            hoja.text(154+ancho+45,y+6,'4,5 km',19,tinta)
            hoja.line(154,y+31,154+ancho*2/3,y+31,verde,7)
            hoja.text(198+ancho*2/3,y+37,'3 km',20,verde)
        hoja.cap('La línea equivale a dos tercios de la barra')
    elif numero==3:
        titulo(hoja,'Perfil en metros · distancia horizontal y altitud')
        for x,y,etiqueta,distancia in ((104,187,'A · 2 400',0),(274,127,'B · 2 460',300),(614,67,'C · 2 520',900)):
            hoja.line(x,y,x,190,'#c9d7e5',2)
            hoja.text(x,221,distancia,20,gris)
            hoja.text(x,y-24 if distancia!=900 else y+35,etiqueta,19,tinta)
        hoja.line(104,190,614,190,gris,2)
        hoja.line(104,187,274,127,azul,5)
        hoja.line(274,127,614,67,verde,5)
        hoja.cap('AB sube 20 % · BC sube 10 %')
    elif numero==4:
        titulo(hoja,'Red fluvial de práctica · seguir las flechas')
        for x,etiqueta in [(100,'A'),(373,'B')]:
            hoja.text(x,82,etiqueta,22,tinta)
            hoja.arrow(x,96,235,154,azul,5)
        hoja.text(205,185,'C',22,azul)
        hoja.arrow(236,157,360,213,azul,5)
        hoja.text(382,221,'D',22,tinta)
        hoja.path('M438 61 L452 98 L439 145 L450 189 L438 237','none',morado,4)
        hoja.text(548,99,'E',23,tinta)
        hoja.arrow(549,112,620,175,verde,4)
        hoja.text(567,211,'Otra cuenca',20,verde)
        hoja.text(510,72,'Divisoria',18,morado,w=146)
        hoja.cap('A y B confluyen en C y continúan hacia D')
    elif numero==5:
        titulo(hoja,'Intersección de capas · una hectárea por celda')
        for i,filas in enumerate(['CCCAA','CCAAA','CCPPP','NNNNN']):
            for j,codigo in enumerate(filas):
                x=65+50*j
                y=66+43*i
                hoja.box(x,y,45,38,{'C':verde,'A':morado,'P':azul,'N':gris}[codigo],6)
                hoja.text(x+22,y+26,codigo,21,blanco)
        for i,t in enumerate(['C · Solo cultivo (7)','A · Ambas capas (5)','P · Solo peligro (3)','N · Ninguna (5)']):
            hoja.text(499,93+41*i,t,21,tinta)
        hoja.cap('12 + 8 − 5 = 15 ha en la unión')
    elif numero==6:
        barras(hoja,'Ejemplo · cobertura en una cuadrícula de 40 celdas',[('1999',28),('2024',22)],'70 % a 55 % · diferencia de 15 puntos',' celdas',40)
    elif numero==7:
        titulo(hoja,'Un píxel de 20 m por 20 m · dos coberturas')
        hoja.box(104,68,160,160,'#e1c28d',0,tinta,2)
        hoja.box(152,69,64,158,verde,0)
        hoja.text(184,154,'8 m',21,blanco)
        hoja.text(469,107,'Franja de vegetación',24,verde)
        hoja.text(469,155,'8 × 20 = 160 m²',24,tinta)
        hoja.text(469,207,'40 % del píxel',21,gris)
        hoja.cap('La mayoría oculta la franja continua')
    elif numero==8:
        matriz(hoja,'Transiciones de cobertura · hectáreas',['Bosque final','Otra final'],[('Bosque al inicio',[48,12]),('Otra al inicio',[12,28])],'Saldo forestal cero · 24 ha cambiaron')
    elif numero==9:
        tarjetas(hoja,'Dos formas de agrupar el territorio',[('Antonio Brack','11 ecorregiones','Dos son marinas'),('Minam','36 ecosistemas','Ámbito continental')],'La pregunta orienta la elección de la leyenda')
    elif numero==21:
        tarjetas(hoja,'Europa · recorrido conceptual de norte a sur',[('Mar del Norte','Wadden','Bancos de arena'),('Arco alpino','Montaña','Valles glaciares'),('Adriático','Venecia','Laguna costera')],'Esquema de paisajes, sin escala de distancia')
    elif numero==32:
        matriz(hoja,'Ejemplo de tierra seca · lluvia y cobertura',['Año 1','Año 2','Año 3'],[('Lluvia (mm)',[200,120,205]),('Cobertura',['70 %','48 %','49 %'])],'La lluvia se recupera antes que la cobertura')
    elif numero==33:
        franjas(hoja,'Destino de 200 toneladas movilizadas',[('Ladera',70),('Canal',50),('Hacia el valle',80)],'La franja representa el balance del modelo')
    elif numero==36:
        franjas(hoja,'Cusco · ejemplo con 9 sectores para revisar',[('Solo aire',4),('Ambos',2),('Solo iluminación',3)],'Se cuentan sectores, sin mezclar unidades')
    elif numero==37:
        matriz(hoja,'Residuos en dos periodos comparables (kg)',['Generados','Recuperados','Restantes'],[('Periodo A',[100,30,70]),('Periodo B',[150,60,90])],'Mejora la recuperación y aumenta el resto')
    elif numero==38:
        barras(hoja,'Inventario simulado · estado de 60 equipos',[('En uso',42),('En evaluación',8),('Con constancia',7),('Sin constancia',3)],'De 10 retirados, 7 documentan entrega')
    elif numero==39:
        franjas(hoja,'Destino frente a 1 000 entregas de referencia',[('Evitadas',300),('Recuperadas',420),('Por confirmar',280)],'Sin registro no equivale a vertido al río')
    elif numero==40:
        matriz(hoja,'Emisiones ficticias por kg de producto · kg CO2e',['Producción','Traslado','Suma parcial'],[('Cadena A',['1,6','0,2','1,8']),('Cadena B',['1,0','0,5','1,5'])],'B emite menos en las dos etapas juntas')
    elif numero==42:
        matriz(hoja,'Uso unitario y demanda total del mismo periodo',['L por unidad','Unidades','Total (L)'],[('Antes',[10,'1 000','10 000']),('Después',[8,'1 400','11 200'])],'El consumo por unidad baja y el total sube')
    elif numero==43:
        tarjetas(hoja,'Copal Sacha · aplicación a una base ficticia',[('−5 %','1 140 mm','Límite inferior'),('Referencia','1 200 mm','Base simulada'),('+5 %','1 260 mm','Límite superior')],'El total anual no fija la lluvia de cada mes')
    elif numero==44:
        barras(hoja,'Cenepred · distritos en riesgo muy alto, ene. a mar. 2027',[('Inundaciones',279),('Mov. en masa',876)],'Dos listas con posibles distritos en común')
    elif numero==45:
        matriz(hoja,'Plazas expuestas · dos opciones de ampliación',['Existentes','Nuevas','Total'],[('Opción A',[60,40,100]),('Opción B',[60,10,70])],'B agrega 30 plazas expuestas menos')
    elif numero==48:
        tarjetas(hoja,'Cuenca del Rímac · informe del 30 de diciembre de 2026',[('Meta física','12 barreras','12 completadas'),('Cobertura','10 quebradas','Lima y Huarochirí')],'Completar obras no elimina todo el riesgo')
    elif numero==49:
        matriz(hoja,'Hogares pendientes de alternativa en dos sectores',['Hogares','Pendientes','Brecha'],[('Sector A',[300,60,'20 %']),('Sector B',[100,40,'40 %'])],'Mayor cantidad en A y mayor proporción en B')
    elif numero==50:
        barras(hoja,'De la propuesta a la ejecución · plan simulado',[('Propuestas',10),('Con responsable',8),('Con recursos',6),('Ejecutadas',4)],'4 de las 10 acciones llegaron a ejecutarse')
    elif numero==51:
        barras(hoja,'Fondo de 100 unidades · ejemplo de planificación',[('Coordinación',25),('Exceso de lluvia',40),('Déficit de agua',30),('Margen',5)],'Necesidades diferentes en un mismo periodo')
    elif numero==52:
        matriz(hoja,'Plan de cuenca · tres criterios obligatorios',['Costo ≤ 90','Hogares ≥ 60','Con acuerdo'],[('A',[70,65,'No']),('B',[85,63,'Sí']),('C',[95,82,'Sí'])],'Solo B satisface las tres condiciones')
    else:
        raise ValueError('Tema de geografía desconocido')
    return hoja.out()

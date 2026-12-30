"""Indicadores de proceso e impacto para proyectos escolares de primero de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,arena,lila,menta,tabla,texto
colores=[azul,verde,violeta,'#904608']
fondos=[cielo,menta,lila,arena]

def cantidad(v,unidad):
    v=str(v).replace('.',',')
    return 'S/ '+v if unidad=='S/' else (v+' '+unidad).strip()

def comparacion(d,campos,meta):
    titulo,*filas,unidad=campos
    limite=float(filas.pop()[0]) if meta else 0
    unidad=unidad[0]
    mayor=max([limite]+[float(fila[1]) for fila in filas])
    if unidad=='%':mayor=100
    alto=147/len(filas)
    texto(d,360,51,titulo[0],631,tinta,23)
    for i,(nombre,valor) in enumerate(filas):
        y=62+(i+.5)*alto
        texto(d,133,y+7,nombre,194,tinta,20)
        d.box(246,y-14,295,28,'#e9f0f8',4)
        d.box(246,y-14,295*float(valor)/mayor,28,colores[i],4)
        texto(d,613,y+7,cantidad(valor,unidad),128,colores[i],20)
    if meta:
        x=246+295*limite/mayor
        d.line(x,65,x,208,'#903912',4)
        texto(d,x,239,'Meta '+cantidad('%g'%limite,unidad),168,'#903912',18)
    else:
        d.line(246,214,541,214,gris,1.8)
        texto(d,246,237,'0',79,gris,17)
        texto(d,541,237,cantidad('%g'%mayor,unidad),135,gris,17)

def partes(d,campos):
    titulo,*datos=campos
    texto(d,360,51,titulo[0],621,tinta,23)
    total=sum(float(v)for _,v in datos)
    x=51
    for i,(nombre,v)in enumerate(datos):
        ancho=618*float(v)/total
        d.box(x,73,ancho,48,colores[i],1)
        x+=ancho
        ancho=628/len(datos)
        centro=46+(i+.5)*ancho
        d.box(centro-ancho/2+5,139,ancho-10,91,fondos[i],12)
        texto(d,centro,174,nombre,ancho-22,colores[i],21)
        texto(d,centro,212,str(v).replace('.',','),ancho-19,tinta,25)

def evolucion(d,campos):
    titulo,unidad,limite,*datos=campos
    texto(d,360,44,titulo[0],629,tinta,23)
    minimo=float(limite[0])
    mayor=max([minimo]+[float(v)for _,v in datos])
    y=lambda v:201-float(v)/mayor*118
    x=lambda i:113+i*490/(len(datos)-1)
    d.line(82,201,639,201,gris,2)
    d.line(82,y(minimo),639,y(minimo),'#904608',3)
    for i,(nombre,v) in enumerate(datos):
        if i:d.line(x(i-1),y(datos[i-1][1]),x(i),y(v),azul,4)
        d.dot(x(i),y(v),7,azul)
        texto(d,x(i),y(v)-14,cantidad(v,unidad[0]),111,tinta,18)
        texto(d,x(i),231,nombre,133,gris,19)
    texto(d,43,y(minimo)+6,'%g'%minimo,55,'#904608',17)
    texto(d,45,207,0,38,gris,17)

def regla(d):
    texto(d,360,46,'Longitudes de cinco tiras de papel en milímetros',633,tinta,23)
    x=lambda v:81+(v-196)*62
    d.box(x(198),81,x(202)-x(198),108,menta,4)
    d.line(x(196),143,x(205),143,tinta,3)
    for v in range(196,206):
        d.line(x(v),136,x(v),151,tinta,2)
        texto(d,x(v),176,v,52,tinta,19)
    for v in [197,198,200,202,204]:
        d.dot(x(v),115,10,verde if 198<=v<=202 else '#943a12')
    texto(d,360,225,'Referencia de 200 mm con tolerancia de 2 mm',625,gris,22)

def ind7(codigo):
    numero=int(codigo)
    clase,campos,pie=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,243,blanco,18)
    if clase=='cuadro':
        alto=min(53,211/len(campos))
        tabla(d,campos,642,39,alto,134-len(campos)*alto/2)
    elif clase in ['meta','barras']:comparacion(d,campos,clase=='meta')
    elif clase=='partes':partes(d,campos)
    elif clase=='evolucion':evolucion(d,campos)
    elif clase=='regla':regla(d)
    else:raise ValueError('Indicador desconocido')
    d.cap(pie,tinta)
    return d.out()

esquemas = {1: ['meta', [['Pedidos completos en el ensayo'], ['Completos', '85'], ['90'], ['%']], 'La meta equivale a 18 pedidos completos de 20'],
 2: ['cuadro',
     [['Aspecto', 'Registro', 'Indicador'],
      ['Proceso', '4 de 5', '80 % realizadas'],
      ['Producto', 'Tarjetas', '100 terminadas'],
      ['Resultado', '18 de 24', '75 % sin ayuda']],
     'Cada cifra responde una pregunta diferente'],
 3: ['meta',
     [['Espera media del servicio escolar'], ['Inicio', '8'], ['Semana 1', '6'], ['5'], ['min']],
     'La espera bajó dos minutos y debe bajar uno más'],
 4: ['cuadro',
     [['Errores', 'Ensayo', 'Acción'],
      ['0 o 1', '1 error', 'Corregir'],
      ['2 o 3', '3 errores', 'Revisar plantilla'],
      ['4 o más', '4 errores', 'Pausar y probar']],
     'Regla acordada para lotes de veinte guías'],
 5: ['regla', [], 'Se admiten los extremos de 198 y 202 milímetros'],
 6: ['partes',
     [['Ocho controles previstos'], ['Sin error', '5'], ['Con error', '1'], ['Sin dato', '2']],
     'Se documentaron seis de los ocho controles'],
 7: ['partes',
     [['Treinta organizadores clasificados una sola vez'], ['Solo medida', '4'], ['Ambas', '2'], ['Solo etiqueta', '3'], ['Sin fallas', '21']],
     'Nueve piezas requieren corrección aunque hay once fallas'],
 8: ['cuadro',
     [['Día', 'Revisadas', 'Acumulado'],
      ['Lunes', '8', '8'],
      ['Martes', '10', '18'],
      ['Miércoles', '12', '30'],
      ['Jueves previsto', '12', '42'],
      ['Viernes previsto', '12', '54']],
     'Si se mantienen doce por día se llegará a 54 de 60'],
 9: ['partes',
     [['Cuarenta compromisos evaluados al viernes'], ['A tiempo', '30'], ['Con retraso', '5'], ['Pendientes', '5']],
     'Se excluyen los diez pedidos que vencen el lunes'],
 10: ['barras',
      [['Cumplimiento en dos revisiones del mismo lote'], ['Primer intento', '80'], ['Tras el ajuste', '95'], ['%']],
      'Se recuperaron seis sobres y quedan dos por corregir'],
 11: ['cuadro',
      [['Lote', 'Revisadas', 'Cumplen'], ['A', '5', '5'], ['B', '5', '4'], ['C', '5', '3'], ['Muestra total', '15', '12']],
      'Se revisaron quince tarjetas de un total de ciento veinte'],
 12: ['barras',
      [['Incidencias registradas por tipo de problema'], ['Manchas', '12'], ['Bordes', '6'], ['Dirección', '2'], ['casos']],
      'La barra más larga indica frecuencia y no gravedad'],
 13: ['evolucion',
      [['Espera media y máximo de diez minutos'], ['min'], ['10'], ['Lun', '4'], ['Mar', '6'], ['Mié', '7'], ['Jue', '9']],
      'La espera crece sin superar todavía el máximo de diez'],
 14: ['cuadro',
      [['Medida', 'Antes', 'Con plantilla'], ['Errores en 50', '10', '4'], ['Proporción', '20 %', '8 %'], ['Tiempo', '12 minutos', '14 minutos']],
      'La segunda ronda cumple ambos límites de la prueba'],
 15: ['partes',
      [['Cincuenta estudiantes del grupo previsto'], ['Con atención registrada', '40'], ['Sin atención registrada', '10']],
      'Las 64 consultas incluyen visitas repetidas y de otros grados'],
 16: ['partes',
      [['Veinte personas en el ensayo de orientación'], ['Con plano', '11'], ['Con audio', '5'], ['Con otra indicación', '4']],
      'El plano y el audio permiten dieciséis logros con la guía'],
 17: ['cuadro',
      [['Indicador', 'Cálculo', 'Resultado'], ['Participación', '20 de 40', '50 %'], ['Satisfacción', '15 de 20', '75 %']],
      'Una tasa de respuesta y una proporción favorable'],
 18: ['meta',
      [['Cobertura relativa en dos turnos de tamaños distintos'], ['Mañana', '60'], ['Tarde', '80'], ['80'], ['%']],
      'Solo el turno de la tarde alcanza el mínimo previsto'],
 19: ['cuadro',
      [['Momento', 'Antes', 'Después'], ['Preparación', '3 min', '10 min'], ['Atención', '9 min', '5 min'], ['Total', '12 min', '15 min']],
      'Minutos consecutivos para una misma persona'],
 20: ['partes',
      [['Situación de veinte participantes una semana después'], ['Conservan el logro', '12'], ['Requieren apoyo', '4'], ['Sin observación', '4']],
      'Doce de los dieciséis que regresaron repitieron el logro'],
 21: ['partes',
      [['Destino de 1200 gramos de cartulina'], ['En la maqueta', '840'], ['En reserva', '240'], ['Descarte', '120']],
      'La suma de los tres destinos recupera la masa inicial'],
 22: ['cuadro',
      [['Registro', 'Mes 1', 'Mes 2'], ['Juegos', '40', '60'], ['Metros totales', '200', '240'], ['Metros por juego', '5', '4']],
      'Mejoró el uso por juego y aumentó el consumo mensual'],
 23: ['cuadro',
      [['Jornada', 'Un solo uso', 'Reutilizable'], ['1', '15 g', '75 g'], ['5', '75 g', '75 g'], ['6', '90 g', '75 g'], ['8', '120 g', '75 g']],
      'Cartón acumulado para brindar el mismo servicio'],
 24: ['partes',
      [['Destino informado de 50 kg de papel separado'], ['Aceptado', '36'], ['No aceptado', '9'], ['En almacén', '5']],
      'El aprovechamiento final requeriría otra constancia'],
 25: ['barras',
      [['Consumo estimado para atender a sesenta visitantes'], ['A en 4 horas', '400'], ['B en 8 horas', '480'], ['B en 6 horas', '360'], ['Wh']],
      'Comparación con potencias constantes y horarios simulados'],
 26: ['cuadro',
      [['Periodo', 'Total y días', 'Litros al día'],
       ['Inicial', '600 L en 10 días', '60'],
       ['Posterior', '432 L en 8 días', '54'],
       ['Diferencia diaria', '60 menos 54', '6']],
      'En ocho días la referencia inicial equivale a 480 litros'],
 27: ['cuadro',
      [['Papel adicional', 'A', 'B'], ['Fundas', '200 g', '120 g'], ['Reposiciones', '0 g', '96 g'], ['Total', '200 g', '216 g']],
      'La comparación mantiene veinte tarjetas útiles en ambos casos'],
 28: ['barras',
      [['Gasto simulado en planchas de cartón'], ['Presupuesto', '60'], ['Nueva cantidad', '72'], ['Gasto final', '96'], ['S/']],
      'El cambio de cantidad añade S/ 12 y el de precio S/ 24'],
 29: ['cuadro',
      [['Medida', 'Lote A', 'Lote B'],
       ['Costo simulado', 'S/ 120', 'S/ 135'],
       ['Iniciadas', '30', '30'],
       ['Aptas', '24', '27'],
       ['Costo por apta', 'S/ 5', 'S/ 5']],
      'Una unidad apta cuesta S/ 5 en ambos ensayos'],
 30: ['partes',
      [['Presupuesto de la siguiente edición en soles'], ['Gastos que continúan', '48'], ['Reposición prevista', '36']],
      'Se requieren S/ 84 si el aporte no se repite'],
 31: ['partes',
      [['Destino de los S/ 160 previstos en la comparación'], ['Impresiones', '95'], ['Preparación', '28'], ['Ahorro neto', '37']],
      'La mejora reduce el gasto total estimado de S/ 160 a S/ 123'],
 32: ['cuadro',
      [['Indicador', 'Servicio A', 'Servicio B'], ['Gasto', 'S/ 120', 'S/ 180'], ['Logros', '24', '30'], ['Soles por logro', '5', '6']],
      'Solo B cumple el mínimo de 28 logros con hasta S/ 185'],
 33: ['partes',
      [['Cuarenta organizadores en una ronda simulada'], ['Colocados', '30'], ['Disponibles al cierre', '10']],
      'S/ 180 de cobros y S/ 200 de pagos en la simulación'],
 34: ['cuadro',
      [['Dato', 'Valor comunicado'],
       ['Microempresas', '142 postulantes'],
       ['Pequeñas empresas', '33 postulantes'],
       ['Selección prevista', '32 empresas'],
       ['Tope por propuesta', 'S/ 28 500']],
      'ProInnóvate · información del 22 de octubre de 2026'],
 35: ['cuadro',
      [['Indicador', 'Versión A', 'Versión B'], ['Logros entre 20', '15', '17'], ['Descarte', '70 g', '90 g'], ['Costo', 'S/ 42', 'S/ 48']],
      'B cumple las tres condiciones mientras A requiere ajuste'],
 36: ['cuadro',
      [['Indicador', 'Ensayo 1', 'Ensayo 2'], ['Logro', '70 %', '90 %'], ['Descarte', '150 g', '110 g'], ['Costo', 'S/ 44', 'S/ 54']],
      'Mejoran el logro y el descarte, pero queda un exceso de S/ 4']}

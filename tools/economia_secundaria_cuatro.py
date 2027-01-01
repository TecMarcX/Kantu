"""Economía y ciudadanía en el Perú y América Latina para cuarto de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, cielo, menta, arena, rosa, lila, oscuro
from fisica_secundaria_uno import rotulo
from economia_secundaria_dos import barras, partes, recorrido, calendario, pares
from economia_secundaria_tres import comparar


def eco10(codigo):
    numero = int(codigo)
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    if numero <= 18:
        comercio(d, numero)
    elif numero <= 36:
        obligaciones(d, numero)
    elif numero <= 51:
        decisiones(d, numero)
    else:
        proteccion(d, numero)
    d.cap(titulos[numero - 1], tinta)
    return d.out()


def cuadro(d, titulo, filas):
    """Cuatro categorías en dos columnas con la misma jerarquía."""
    rotulo(d, 360, 48, titulo, 633, tinta, 24)
    for i, (nombre, dato) in enumerate(filas):
        x = 198 + (i % 2) * 324
        y = 103 + (i // 2) * 92
        d.box(x - 154, y - 39, 308, 80, [cielo, menta, lila, arena][i], 12)
        rotulo(d, x, y - 6, nombre, 280, oscuro, 21)
        rotulo(d, x, y + 24, dato, 280, tinta, 20)


def comercio(d, n):
    if n == 1:
        partes(d, 'Tres lotes que suman 80 000 kg', [('Compra 1', 39560, '39 560 kg', azul), ('Compra 2', 21160, '21 160 kg', violeta), ('Compra 3', 19280, '19 280 kg', oscuro)], 80000)
    elif n == 2:
        partes(d, 'Ecuador a Perú · respaldo de 500 cuadernos', [('Con evidencia', 320, '320 · 64 %', azul), ('Por comprobar', 180, '180 · 36 %', rojo)], 500)
    elif n == 3:
        barras(d, 'Cobertura inicial según la unidad elegida', [('Líneas', 92, '92 %', azul), ('Valor', 70, '70 %', violeta)], 100)
    elif n == 4:
        calendario(d, 'La aplicación empieza después de la firma', [('Agosto 2006', 'Firma'), ('Marzo 2009', 'Vigencia'), ('2026', 'Veinte años de la firma')])
    elif n == 5:
        barras(d, 'Primer semestre · millones de dólares', [('Brasil', 15.2, '15,2', azul), ('Chile', 5.3, '5,3', violeta), ('EE. UU.', 5.3, '5,3', oscuro), ('Otros', 5, '≈ 5', rojo)], 15.2)
    elif n == 6:
        partes(d, 'Distribución previa a otros gastos', [('Perú', 8000, 'S/ 8000', azul), ('Ecuador', 2500, 'S/ 2500', violeta), ('Operador', 1500, 'S/ 1500', oscuro)], 12000)
    elif n == 7:
        barras(d, 'Asistencia a las ferias de 2026', [('Bogotá oficial', 16, '16', azul), ('Milán oficial', 8, '8', azul), ('Independientes', 5, '5', violeta)], 21)
    elif n == 8:
        partes(d, 'Financiamiento acumulado · S/ 5,8 millones', [('2025', 1.5, 'S/ 1,5 millones', violeta), ('Enero a noviembre 2026', 4.3, 'S/ 4,3 millones', azul)], 5.8)
    elif n == 9:
        recorrido(d, 'Participación patrimonial · anuncio de 2024', [('CAF', 'Aprobación con un tope'), ('COFIDE', 'Inversión prevista'), ('Proyectos', 'Falta revisar resultados')], True)
    elif n == 10:
        partes(d, 'Inversionistas en la emisión social de 2024', [('COFIDE · 25 %', 33.75, 'S/ 33,75 millones', azul), ('Otros · 75 %', 101.25, 'S/ 101,25 millones', violeta)], 135)
    elif n == 11:
        comparar(d, 'Promedios en millones de dólares', [('Por colocación', '701,24 ÷ 29', '≈ 24,18'), ('Por empresa', '701,24 ÷ 18', '≈ 38,96')])
    elif n == 12:
        barras(d, 'Grupos de ahorro · dos puntos de control', [('Previstos', 20, '20', oscuro), ('Formados', 18, '18', azul), ('Activos', 15, '15', violeta)], 20)
    elif n == 13:
        partes(d, 'Capacidad del centro de acopio · 35 toneladas', [('Quinua almacenada', 15, '15 toneladas', azul), ('Espacio libre', 20, '20 toneladas', verde)], 35)
    elif n == 14:
        comparar(d, 'S/ 12 por envase en dos expedientes', [('Precios iguales', 'Sube el flete', 'Indicio'), ('Pacto explícito', 'Fijan un mínimo', 'Acuerdo')])
    elif n == 15:
        comparar(d, 'Duración de dos pasos consecutivos', [('Situación inicial', '7 h + 5 h', '12 h'), ('Con el cambio', '4 h + 6 h', '10 h')])
    elif n == 16:
        partes(d, 'Papayal · cofinanciamiento y supuesto escolar', [('Anunciado · 70 %', 106120, 'S/ 106 120', azul), ('Supuesto · 30 %', 45480, 'S/ 45 480', violeta)], 151600)
    elif n == 17:
        barras(d, 'Adultos con cuenta · tercer trimestre de 2026', [('Área urbana', 69.6, '69,6 %', azul), ('Área rural', 45.3, '45,3 %', violeta), ('Nacional', 65.7, '65,7 %', oscuro)], 100)
    elif n == 18:
        recorrido(d, 'Cada institución tiene una función distinta', [('SMV', 'Promueve la prevención'), ('Fiscalía', 'Investiga y acusa'), ('Juzgado', 'Examina y resuelve')])


def obligaciones(d, n):
    if n == 19:
        recorrido(d, 'Del impuesto al destino de los recursos', [('Norma', 'Establece el impuesto'), ('SUNAT', 'Orienta y recauda'), ('Presupuesto', 'Autoriza los gastos')])
    elif n == 20:
        cuadro(d, 'S/ 390 en tributos y S/ 50 por un contrato', [('Impuesto', 'S/ 240'), ('Arbitrio', 'S/ 60'), ('Contribución legal', 'S/ 90'), ('Servicio privado', 'S/ 50')])
    elif n == 21:
        comparar(d, 'Impuesto por pagar · S/ 270 − S/ 180 = S/ 90', [('Venta', 'S/ 1500 × 18 %', 'S/ 270'), ('Compra válida', 'S/ 1000 × 18 %', 'S/ 180')])
    elif n == 22:
        partes(d, 'Deuda simulada de S/ 9200 al inicio', [('Abono registrado', 3200, 'S/ 3200', azul), ('Pendiente al corte', 6000, 'S/ 6000', rojo)], 9200)
    elif n == 23:
        partes(d, 'Notificaciones de SUNAT · julio de 2026', [('Primer grupo', 4320, '4320 personas', azul), ('Segundo grupo', 5742, '5742 personas', violeta)], 10062)
    elif n == 24:
        comparar(d, 'Ejemplo de importación · dos tasas posibles', [('Tasa supuesta', 'S/ 8000 × 6 %', 'S/ 480'), ('Preferencia', 'S/ 8000 × 0 %', 'S/ 0')])
    elif n == 25:
        comparar(d, 'Interés mensual · S/ 700 de saldo en ambos', [('Abono al 2 %', 'S/ 6 + S/ 4', 'S/ 10'), ('Abono al 1 %', 'S/ 12 + S/ 1', 'S/ 13')])
    elif n == 26:
        comparar(d, 'La cuota menor suma S/ 60 adicionales', [('Cuota de S/ 130', '14 × S/ 130', 'S/ 1820'), ('Cuota de S/ 160', '11 × S/ 160', 'S/ 1760')])
    elif n == 27:
        cuadro(d, 'Cancelación total · revisar el borrador', [('Capital', 'S/ 2400'), ('Interés devengado', 'S/ 36'), ('Interés futuro', 'S/ 180 observados'), ('Cargo cuestionado', 'S/ 25 observados')])
    elif n == 28:
        calendario(d, 'Qué muestra cada registro de capital', [('Marzo', 'Cierre de S/ 960'), ('3 de abril', 'Pago S/ 240'), ('Luego', 'Saldo de S/ 720')])
    elif n == 29:
        cuadro(d, 'Separar el origen de la deuda de la cobranza', [('Obligación', 'Contrato y movimientos'), ('Hora del contacto', '21 h en el caso'), ('Tercero ajeno', 'Aviso de morosidad'), ('Evidencia', 'Fechas y destinatarios')])
    elif n == 30:
        comparar(d, 'Importe inicial de S/ 592 sin otros cambios', [('Abono parcial', '592 − 580', 'Faltan S/ 12'), ('Pago total', '592 − 592', 'Saldo cero')])
    elif n == 31:
        cuadro(d, 'Identifica el régimen antes de leer los montos', [('SNP', 'Administrado por la ONP'), ('SPP', 'Administrado por AFP'), ('SNP · base', 'Fondo solidario'), ('SPP · base', 'Cuenta individual')])
    elif n == 32:
        comparar(d, 'El 10 % representa solo la capitalización', [('SNP del caso', 'S/ 2000 × 13 %', 'S/ 260'), ('Capital al SPP', 'S/ 2000 × 10 %', 'S/ 200')])
    elif n == 33:
        rotulo(d, 360, 47, 'Meses distintos con al menos un registro', 632, tinta, 24)
        for j, nombre in enumerate(['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Set']):
            x = 159 + j * 60
            rotulo(d, x, 88, nombre, 56, rojo if j in (4, 5) else oscuro, 18)
            for i, aparece in enumerate((j < 6, j >= 4, True)):
                d.box(x - 24, 101 + i * 46, 48, 35, (azul, violeta, oscuro)[i] if aparece else cielo, 4)
                if aparece:
                    rotulo(d, x, 125 + i * 46, '1', 40, blanco, 19)
        for i, nombre in enumerate(('Lista A', 'Lista B', 'Unión')):
            rotulo(d, 81, 125 + i * 46, nombre, 87, tinta, 19)
    elif n == 34:
        cuadro(d, 'Los cuatro pilares considerados en la ley', [('No contributivo', 'Cobertura pública'), ('Semicontributivo', 'Complemento público'), ('Contributivo', 'Financiado con aportes'), ('Voluntario', 'Ahorro adicional')])
    elif n == 35:
        partes(d, 'Tiempo acumulado · 144 meses sin cruces', [('Primer periodo', 84, '84 meses', azul), ('Segundo periodo', 60, '60 meses', violeta)], 144)
    elif n == 36:
        comparar(d, 'El pago adicional corresponde a una sola vez', [('Doce pensiones', '12 × S/ 800', 'S/ 9600'), ('Total anual', 'S/ 9600 + S/ 200', 'S/ 9800')])


def decisiones(d, n):
    if n == 37:
        comparar(d, 'El tope es S/ 2450 y se exige sustento hídrico', [('Sin sustento', '40 × S/ 56', 'S/ 2240'), ('Con sustento', '40 × S/ 60', 'S/ 2400')])
    elif n == 38:
        cuadro(d, 'Madera intervenida · diciembre de 2026', [('San Gabán', '2540,184 pies tablares'), ('Juliaca', '2332,842 pies tablares'), ('Suma del detalle', '4873,026 pies tablares'), ('Total publicado', '4873,032 pies tablares')])
    elif n == 39:
        partes(d, 'Demanda de musgo evitada en el modelo', [('Rediseño · 15 aulas', 11.25, '11,25 kg', azul), ('Sin adorno · 9 aulas', 6.75, '6,75 kg', violeta)], 18)
    elif n == 40:
        pares(d, 'Aforo simulado de ocho personas por grupo', [('3 grupos', '7 + 7 + 6', '20 visitas', 'Cumple'), ('2 grupos', '10 + 10', '20 visitas', 'Excede')])
    elif n == 41:
        partes(d, 'Evidencia laboral de un pedido de 500 prendas', [('Taller 1 · sí', 100, '100 prendas', azul), ('Taller 2 · sí', 150, '150 prendas', violeta), ('Taller 3 · falta', 250, '250 prendas', rojo)], 500)
    elif n == 42:
        barras(d, 'Cajas según su destino en el caso simulado', [('Reutilizadas', 360, '360', azul), ('En reparación', 90, '90', violeta), ('Descartadas', 30, '30', rojo), ('Sin devolver', 120, '120', oscuro)], 360)
    elif n == 43:
        cuadro(d, 'El uso previsto ayuda a clasificar la compra', [('Para reventa', '90 cuadernos'), ('Para uso familiar', '2 cuadernos'), ('Para el micronegocio', 'Servicio de alarma'), ('Qué revisar', 'Giro y asimetría')])
    elif n == 44:
        comparar(d, 'Cacao en dos envases de distinto tamaño', [('Envase de 200 g', '200 g × 30 %', '60 g'), ('Envase de 150 g', '150 g × 40 %', '60 g')])
    elif n == 45:
        comparar(d, 'Seis cajas con reparto opcional de S/ 24', [('Con recojo', '6 × S/ 45', 'S/ 270'), ('Con reparto', 'S/ 270 + S/ 24', 'S/ 294')])
    elif n == 46:
        comparar(d, 'Recargo sin anuncio previo en el caso', [('Precio visible', '2 × S/ 95', 'S/ 190'), ('Cobro en caja', 'S/ 190 × 1,04', 'S/ 197,60')])
    elif n == 47:
        partes(d, 'Solo cuentan los cuadernos de tapa dura', [('Vendidos', 78, '78', azul), ('Disponibles', 22, '22', violeta), ('Sin acreditar', 20, '20', rojo)], 120)
    elif n == 48:
        barras(d, 'Solo coincide el modelo Sol del lote 31', [('Sol · lote 31', 12, '12', rojo), ('Sol · lote 33', 8, '8', azul), ('Modelo Río', 5, '5', violeta)], 12)
    elif n == 49:
        pares(d, 'Oferta y entrega · diferencias comprobables', [('Bolsillos', '10 ofrecidos', '5 recibidos', 'Faltan 5'), ('Fundas', '5 ofrecidas', '2 recibidas', 'Faltan 3')])
    elif n == 50:
        partes(d, 'Doce días de reparación fuera del cómputo', [('Ya utilizados', 70, '70 días', azul), ('Restantes', 110, '110 días', violeta)], 180)
    elif n == 51:
        calendario(d, 'Revisar el tiempo y la causa de la falla', [('Día 0', 'Recepción'), ('Día 12', 'Falla vinculada'), ('Día 30', 'Fin del plazo del ejemplo')])


def proteccion(d, n):
    if n == 52:
        calendario(d, 'Vigencia del permiso supuesto para avisos', [('Día 1', 'Consentimiento'), ('Día 8', 'Revocación'), ('Días 9 y 14', 'Sin cobertura')], True)
    elif n == 53:
        recorrido(d, 'Acceso a un establecimiento en el mismo turno', [('Hecho', 'Ingresos desiguales'), ('Contraste', 'Aforo y reglas'), ('Evaluación', 'Justificación objetiva')])
    elif n == 54:
        comparar(d, 'Costo de la barrera para dejar el servicio', [('Suscripción', '1 mes', 'S/ 16'), ('Viaje exigido', '6 × S/ 16', 'S/ 96')])
    elif n == 55:
        cuadro(d, 'Separa la disconformidad del trato recibido', [('Pedido', '8 títulos concretos'), ('Entrega conforme', '5 de los 8 títulos'), ('Reclamo', '3 títulos distintos'), ('Queja', 'Trato en la atención')])
    elif n == 56:
        partes(d, 'Acceso al libro en la primera maqueta', [('Enlace de 8 a 18 h', 10, '10 horas', azul), ('Enlace ausente', 14, '14 horas', rojo)], 24)
    elif n == 57:
        rotulo(d, 360, 47, 'Feriado el miércoles 15 · mes imaginario', 642, tinta, 24)
        for j, dia in enumerate(('Lun', 'Mar', 'Mié', 'Jue', 'Vie')):
            rotulo(d, 168 + 111 * j, 82, dia, 91, oscuro, 20)
        habiles = 0
        for i in range(4):
            rotulo(d, 71, 116 + i * 39, 'Sem. ' + str(i + 1), 75, tinta, 16)
            for j in range(5):
                fecha = 6 + 7 * i + j
                if fecha > 27:
                    break
                x, y = 168 + j * 111, 110 + i * 39
                habiles += int(fecha != 15)
                d.box(x - 49, y - 16, 98, 32, rosa if fecha == 15 else menta if fecha == 27 else cielo, 6)
                rotulo(d, x, y + 6, '15 libre' if fecha == 15 else f'{fecha} · {habiles}.º', 86, tinta, 17)
        rotulo(d, 440, 234, 'Fecha del mes · día hábil acumulado', 411, tinta, 19)
    elif n == 58:
        comparar(d, 'Restar el monto cuestionado en cada recibo', [('Agua', 'S/ 92 − S/ 27', 'S/ 65'), ('Internet', 'S/ 110 − S/ 30', 'S/ 80')])
    elif n == 59:
        partes(d, 'Devolución pactada de S/ 480', [('Pagado', 260, 'S/ 260', azul), ('Vencido', 60, 'S/ 60', rojo), ('Por vencer', 160, 'S/ 160', violeta)], 480)
    elif n == 60:
        cuadro(d, 'Sanción, devolución y corrección del anuncio', [('Multa', 'S/ 4200 de sanción'), ('Tres cobros', '3 × S/ 90'), ('Devolución', 'S/ 270 al consumidor'), ('Otra medida', 'Corregir publicidad')])
    elif n == 61:
        partes(d, 'S/ 8 adicionales en las ochenta operaciones', [('50 con aceptación', 5, 'S/ 5', azul), ('30 sin aceptación', 3, 'S/ 3', rojo)], 8)
    elif n == 62:
        cuadro(d, 'Servicio escolar · decisión comunicada en 2026', [('Pensiones', '4 × S/ 850'), ('Devolución principal', 'S/ 3400'), ('Multa', '5,5 UIT'), ('Intereses legales', 'Requieren otros datos')])
    elif n == 63:
        barras(d, 'Aciertos de veinte intentos por situación', [('Pedido', 18, '18 · 90 %', azul), ('Agua', 12, '12 · 60 %', rojo), ('Telefonía', 15, '15 · 75 %', violeta)], 20)

titulos = ['Compras de aceituna en Tacna',
 'Dos lotes en un envío andino',
 'Una misma lista con dos medidas',
 'Dos fechas para el acuerdo con Chile',
 'Aceitunas y derivados en 2026',
 'Distribución de un paquete de S/ 12 000',
 'Quiénes forman la delegación',
 'Dos periodos de desembolsos',
 'De la aprobación al impacto',
 'Una emisión de S/ 135 millones',
 'Mercado primario en enero–abril de 2026',
 'Seguimiento simulado de grupos',
 'Un cierre simulado en Vizcachani',
 'Dos registros y una pregunta',
 'Dos pasos de una operación simulada',
 'Plan con presupuesto supuesto',
 'Tenencia de cuenta en 2026',
 'Tres funciones ante un delito económico',
 'Tres etapas con funciones distintas',
 'Una lista de S/ 440',
 'Operaciones gravadas en 2026',
 'Un saldo a fecha de corte',
 'Capacitación comunicada en julio',
 'Arancel sobre una base de S/ 8000',
 'Un abono de S/ 300 y dos escenarios',
 'Cuotas y plazos en dos anuncios',
 'Liquidación al día de cancelación',
 'El mes del reporte cambia la lectura',
 'Dos asuntos requieren dos evidencias',
 'Lo que acredita cada importe',
 'Dos bases de financiamiento',
 'Componentes sobre una base de S/ 2000',
 'Un año con registros superpuestos',
 'Financiamiento y finalidad',
 'Periodos sin superposición',
 'Dos conceptos en un año ficticio',
 'Un pedido de cuarenta prendas',
 'Puno, contraste en pies tablares',
 'Decoración escolar sin extracción',
 'Veinte visitantes en el caso simulado',
 'Dos mediciones de la cobertura',
 'Destino de seiscientas cajas',
 'Una librera en tres operaciones',
 'Diferente concentración, igual masa',
 'Seis cajas con precio final',
 'La diferencia de la tarjeta',
 'Un mínimo de 120 cuadernos',
 'Alerta simulada del modelo Sol',
 'Cinco mochilas del modelo anunciado',
 'Un plazo de 180 días',
 'Una nueva reparación bajo condiciones',
 'El permiso se revoca el día 8',
 'Revisión de una diferencia de trato',
 'Acceso y salida de una suscripción',
 'Dos hechos de una misma visita',
 'Una maqueta de veinticuatro horas',
 'Quince días hábiles en el ejemplo',
 'Dos recibos y dos expedientes',
 'Seguimiento de un acuerdo',
 'Tres decisiones con fines distintos',
 'Ochenta operaciones con S/ 0,10 extra',
 'Una decisión con varios efectos',
 'Prueba de tres rutas de consumo']

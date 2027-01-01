"""Gráficos de las pruebas y mediciones de Indagación de quinto de secundaria."""

from functools import lru_cache
import json
from pathlib import Path

from figures import SVG as Lienzo, drawicon, ink as tinta, white as blanco
from indagacion_secundaria_cuatro import bandas, barras, curva, iniciar, pares, tarjetas

colores = ("#245cac", "#08755d", "#6944a4")
fondos = ("#e4f0ff", "#dcf5ef", "#f1eaff")


@lru_cache(maxsize=1)
def fichas():
    ruta = Path(__file__).resolve().parents[1] / "content/peru/series/g11cti.json"
    return {ficha["id"][-2:]: ficha for ficha in json.loads(ruta.read_text(encoding="utf-8"))}


def esquema(hoja, ficha):
    """Representa las tres acciones o condiciones en su orden de lectura."""
    for i, (parte, icono) in enumerate(zip(ficha["diagram"]["items"], ficha["iconos"], strict=True)):
        x = 136 + 224 * i
        hoja.box(x - 99, 27, 198, 210, fondos[i], 17)
        hoja.dot(x, 79, 35, blanco)
        drawicon(hoja, x, 79, icono, 46)
        hoja.lines(x, 140, parte["label"], 168, 65, 24, colores[i], n=2)
        hoja.lines(x, 191, parte["detail"], 174, 68, 21, tinta, False, n=3)
    hoja.box(25, 263, 670, 62, blanco, 20)
    hoja.lines(360, 294, ficha["diagram"]["title"], 624, 53, 24, tinta, n=2)


def combinaciones(hoja):
    iniciar(
        hoja, "Próxima prueba de soporte y ventilación", "Completar comparaciones que cambien un solo factor"
    )
    hoja.text(335, 85, "Sin corriente", 22, colores[0])
    hoja.text(567, 85, "Con corriente", 22, colores[1])
    for y, fila, datos in (
        (130, "Rejilla", ("3 mm", "Pendiente")),
        (197, "Liso", ("Pendiente", "9 mm")),
    ):
        hoja.text(136, y + 7, fila, 22, tinta)
        for i, dato in enumerate(datos):
            x = 335 + 232 * i
            hoja.box(x - 101, y - 26, 202, 52, fondos[i], 10)
            hoja.text(x, y + 8, dato, 23, colores[i], w=178)


def puntos_caidas(hoja):
    iniciar(
        hoja, "Caídas de láminas de papel · segundos", "El punto rodeado corresponde al roce con la pared"
    )
    for i, (tiempos, categoria) in enumerate((((0.8, 1.0), "Sin vuelta"), ((1.2, 1.4), "Con vuelta"))):
        y = 102 + 73 * i
        hoja.text(118, y + 7, categoria, 23, colores[i])
        hoja.line(220, y, 645, y, "#d9e5ed", 2)
        for tiempo in tiempos:
            x = 244 + (tiempo - 0.8) * 620
            hoja.dot(x, y, 10, colores[i])
            if tiempo == 1.4:
                hoja.dot(x, y, 17, "none", tinta, 2)
            hoja.text(x, y + 39, f"{tiempo:.1f}".replace(".", ","), 22, tinta)


def indagacion11(clave):
    """Devuelve el diagrama o gráfico del tema indicado."""
    ficha = fichas()[clave]
    n = int(clave)
    hoja = Lienzo((n - 1) // 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        barras(
            hoja,
            "Tiempo mediano hasta 30 mm · segundos",
            [("Papel A", 25), ("Papel B", 36)],
            "Diferencia de 11 segundos en la prueba simulada",
        )
    elif n == 2:
        tarjetas(
            hoja,
            "Detecciones simuladas por visita",
            [("Arbolada", "30 ÷ 6", "5 por visita"), ("Otra plaza", "18 ÷ 3", "6 por visita")],
            "Comparar franjas con igual esfuerzo y visibilidad",
        )
    elif n == 3:
        barras(
            hoja,
            "Pérdida de temperatura en 12 minutos · °C",
            [("Referencia", 5), ("Solo corcho", 4), ("Solo funda", 2)],
            "Los vasos empezaron a 24 °C",
        )
    elif n == 4:
        bandas(
            hoja,
            "Mejora de altura compatible · mm",
            [("Apoyo A", 4, 6), ("Apoyo B", 7, 9)],
            "La línea indica el criterio de 6 mm",
            6,
        )
    elif n == 5:
        pares(
            hoja,
            "Tiempo de disolución simulado · segundos",
            [("Grueso", 60, 38), ("Fino", 42, 27)],
            "Barra superior · reposo. Inferior · agitación",
        )
    elif n == 7:
        pares(
            hoja,
            "Lecturas simuladas · unidades de señal",
            [("Papel A", 18, 7), ("Papel B", 20, 11)],
            "Barra superior · tinta. Inferior · blanco",
        )
    elif n == 9:
        barras(
            hoja,
            "Borde libre a dos cargas · mm",
            [("A 30 g", 7), ("A 40 g", 4)],
            "La línea indica el mínimo de 5 mm",
            5,
        )
    elif n == 10:
        pares(
            hoja,
            "Brillo en dos ajustes · escala hasta 255",
            [("Clara", 220, 146), ("Muy clara", 255, 178), ("Más clara", 255, 196)],
            "Barra superior · inicial. Inferior · exposición menor",
        )
    elif n == 12:
        puntos_caidas(hoja)
    elif n == 13:
        barras(
            hoja,
            "Promedio según la unidad analizada · mm",
            [("Por pieza", 7), ("Por lectura", 6)],
            "La pieza A aportó 3 lecturas y la B, una",
        )
    elif n == 15:
        tarjetas(
            hoja,
            "Caudal compatible · mL/s",
            [
                ("Extremo inferior", "112 ÷ 24", "14/3 mL/s"),
                ("Valor central", "120 ÷ 20", "6 mL/s"),
                ("Extremo superior", "128 ÷ 16", "8 mL/s"),
            ],
            "Volumen entre 112 y 128 mL · tiempo entre 16 y 24 s",
        )
    elif n == 16:
        barras(
            hoja,
            "Aberturas superficiales por cm²",
            [("Esponja A", 2), ("Esponja B", 1.5)],
            "Se divide el recuento entre el área de la foto",
        )
    elif n == 17:
        curva(
            hoja,
            "Volumen acumulado en la simulación · mL",
            [(0, 0, 0), (2, 50, 30), (4, 65, 63), (6, 72, 97)],
            100,
            "Minutos · A se marca con círculos y B con cuadrados",
        )
    elif n == 18:
        bandas(
            hoja,
            "Reducciones compatibles con cada montaje · mm",
            [("Montaje 1", 2, 5), ("Montaje 2", 4.3, 6.2)],
            "La línea indica el umbral de utilidad de 4 mm",
            4,
        )
    elif n == 19:
        tarjetas(
            hoja,
            "Dos láminas · unidades del sensor",
            [
                ("Resta constante", "60", "Dos veces −20"),
                ("Razón constante", "64", "Dos veces × 0,8"),
                ("Dato reservado", "64 ± 1", "Intervalo de 63 a 65"),
            ],
            "Las dos predicciones coincidían con una lámina",
        )
    elif n == 20:
        pares(
            hoja,
            "Desempeño de los dos ajustes · porcentaje",
            [("Ajuste A", 80, 20), ("Ajuste B", 90, 40)],
            "Arriba · detecciones. Abajo · avisos sin rajadura",
        )
    elif n == 21:
        bandas(
            hoja,
            "Tiempos de asentamiento de dos aulas · s",
            [("Aula 1", 93, 99), ("Aula 2", 101, 107)],
            "Distinta altura · separar su efecto con otra prueba",
        )
    elif n == 22:
        barras(
            hoja,
            "Media de las diferencias · unidades de la prueba",
            [("Todos", 1), ("Según protocolo", 3)],
            "Conservar el registro de la posición del sensor",
        )
    elif n == 23:
        bandas(
            hoja,
            "Altura del primer rebote · cm",
            [("Firme", 41, 43), ("Espuma", 30, 32)],
            "Misma pelota · caída desde 60 cm",
        )
    elif n == 24:
        combinaciones(hoja)
    else:
        esquema(hoja, ficha)
    return hoja.out()

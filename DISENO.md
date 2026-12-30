# Kantu Perú

Proyecto educativo independiente para estudiantes peruanos desde primaria hasta la universidad. Se lee en un teléfono, con o sin conexión, y también en tableta.

## Dirección visual

- Tinta #152F3A, jade #086B5D, cielo #DBF5EF, coral #B44627, mora #6946A6 y papel #FFFFFF. Cada sección combina un paisaje ilustrado con un color de acción reconocible. El texto y las marcas de selección conservan el significado en escala de grises.
- Plus Jakarta Sans para los títulos y DM Sans para el contenido. El cuerpo parte de 16 px, con un ancho controlado para estudiar en horizontal. El texto de lectura puede ampliarse.
- El motivo del sol naciente entre dos páginas y los andenes conecta el ícono de la app con la portada. Las ilustraciones narran tres momentos de estudio en el Perú.
- Las guías frontend-design y UI/UX Pro Max aportaron criterios de tipografía, contraste, tamaño táctil, retroalimentación y pruebas. Se cambió la primera propuesta de efectos tridimensionales por ilustraciones con textura de libro para mantener una identidad coherente en los tres niveles. La guía huggingface-gradio sirvió para organizar pestañas, bloques de entrada y salida y detalles desplegables con su estado local. No hay backend Python en el teléfono.

## Estructura

    Marca                               Buscar  Guardados
    Colegio            Admisión               Universidad
    Actividad principal ilustrada
    Elección de grado, universidad o carrera
    Lista de estudio con accesos directos
    Inicio        Biblioteca         Práctica       Mi avance

La acción principal de cada portada inicia una actividad real. Las vistas internas dan prioridad al texto alineado a la izquierda. Los simulacros separan la selección de la corrección. En la práctica con ayuda se puede inspeccionar el razonamiento tras responder. Los recursos en línea se identifican antes de abrir un navegador.

## Referencias consultadas

- https://github.com/anthropics/skills/tree/main/skills/frontend-design
- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- https://github.com/huggingface/skills/tree/main/skills/huggingface-gradio
- https://www.gradio.app/guides/controlling-layout
- https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/mobile-android-design
- https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/interaction-design
- https://github.com/pbakaus/impeccable/tree/main/.agents/skills/impeccable/reference

En Android se mantiene la selección ante giros, se da retroalimentación al tocar y se permite ampliar el texto. Las comprobaciones contemplan palabras con tildes, títulos largos, colecciones grandes, pérdida de conexión y listas vacías.

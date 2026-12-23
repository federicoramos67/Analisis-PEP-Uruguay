# PEP Uruguay · 2.0

**¿Cómo se distribuyen los registros de personas políticamente expuestas entre las instituciones uruguayas?**

[English](README.en.md) · [Tablero HTML (descarga)](https://raw.githubusercontent.com/federicoramos67/Analisis-PEP-Uruguay/main/index.html) · [Datos agregados](muestra.json) · [Método en Python](analizar.py)

![Resumen de la distribución institucional](resumen.png)

## Entregables del laboratorio avanzado

- [Análisis institucional y simulación (web)](https://federicoramos67.github.io/Analisis-PEP-Uruguay/analisis.html) · [Informe ejecutivo](informe.pdf) · [Demo audiovisual](demo.mp4).
- [Archivo histórico agregado](historico.json) y [resultados completos](analisis.json).
- DuckDB: tabla de conteos agregados, siete familias por reglas textuales; 938 filas quedan sin clasificar. No es una taxonomía jurídica.
- Archivo histórico: 857 filas, commit del 31/12/2025, no fecha oficial de corte. La diferencia de 4.738 filas no acredita un cambio temporal real.
- Simulación independiente: 2.000 observaciones de calibración y 4.000 de evaluación, semillas 412 y 413. Umbral 1,90 seleccionado por F1 en calibración; precisión 25,3 %, sensibilidad 46,1 %, falsas alertas 420 y omisiones 166. Los resultados son exclusivamente ficticios.
- Pruebas automatizadas: 17 casos; el ZIP básico vuelve a producir exactamente sus propios indicadores y HTML. La imagen superior es del agregado base guardado, no una vista actualizada automáticamente.

Para reproducir el laboratorio avanzado (Python 3.12):

    uv venv --python 3.12
    uv pip install -r requirements-avanzado.txt
    uv run --no-project python ejecutar.py --avanzado
    uv run --no-project python -m unittest discover -v

El video opcional se regenera con Python/Pillow, FFmpeg y Arial en Windows: python video.py RUTA_DE_LA_CARPETA_AVANZADO. Las etiquetas nuevas se rechazan hasta revisión manual para evitar publicar campos inesperados. El ZIP básico no incluye el laboratorio avanzado: este queda en su subcarpeta de resultados.

## Hallazgo principal

El Poder Judicial (623 filas), el Poder Legislativo (424) y la Fiscalía General de la Nación (405) reúnen **1.452 de 5.595 registros, el 25,95 %** del corte del 10 de diciembre de 2026. El Correo figura en 24 registros. El denominador es el total de filas del listado nacional. Para calcular el porcentaje de funcionarios PEP dentro de cada organismo harían falta además sus plantillas de personal.

## Cómo explorar el resultado

Descargá el repositorio y abrí index.html en un navegador. Funciona localmente, sin enviar consultas a terceros. Buscá MTSS, observá las dos etiquetas y activá la agrupación para comparar 17 + 1 con 18. El denominador nacional permanece fijo. La búsqueda filtra la tabla y el subtotal. El botón permite pasar de diez filas al conjunto completo.

## Fuente y calidad

[SENACLAFT · Lista PEP, recurso CSV](https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/resource/fdb17214-13a8-4604-acec-b11a1c612957), Catálogo de Datos Abiertos de Uruguay, licencia de Datos Abiertos de Gobierno de Uruguay. Consulta del 22/12/2026. El servidor informó como última modificación el 10/12/2026. La huella SHA-256 del CSV se conserva en muestra.json. La licencia MIT cubre el código. Las cifras y visualizaciones son elaboración propia.

| Control | Resultado | Interpretación |
|---|---:|---|
| Identificadores distintos | 5.594 | Un identificador se repite. No se eliminan filas por ese motivo. |
| Filas completas repetidas | 0 | Comparación de los cuatro campos normalizados. |
| Cargos vacíos | 1 | La fila cuenta para su organismo. |
| Etiquetas de organismo | 124 | Se convierten a mayúsculas y se unifican espacios. |
| Etiquetas tras la agrupación opcional | 123 | Solo se corrige la variante «SEGRIDAD» del MTSS. No se ha validado un catálogo único de entidades. |

La condición de PEP no indica actividad ilícita. No se estima la edad por cédula, no se asignan niveles de riesgo individual y no se vinculan personas con transacciones. Los campos de identificación se procesan en memoria para control de calidad. Solo se distribuyen agregados en esta versión. Las etiquetas desconocidas bloquean la descarga exportable hasta revisión manual.

## Reproducción y comparación

Python 3.12, biblioteca estándar. Desde la carpeta del proyecto ejecutá uno de estos comandos.

    python ejecutar.py
    python ejecutar.py --actualizar
    python -m unittest discover -v

El primero usa el agregado guardado y el segundo consulta el CSV oficial. Ambos ejecutan pruebas, generan una carpeta nueva dentro de resultados, empaquetan y vuelven a probar el ZIP extraído. Las métricas corresponden al procesamiento local. El CSV cambia con el tiempo. La copia agregada permite recrear el tablero histórico, pero para repetir el control fila por fila se necesita el CSV con la misma huella.

Para comparar con un corte posterior del mismo recurso ejecutá lo siguiente cuando se haya actualizado la fuente.

    python analizar.py --actualizar --anterior muestra.json

La columna de cambio muestra diferencias de conteo por etiqueta. Altas, bajas, reclasificación y cambios de cobertura pueden producir el mismo saldo. El tablero principal solo compara cortes fechados del mismo recurso. El laboratorio avanzado compara por separado el archivo histórico de 857 filas, cuya fecha de corte oficial no está confirmada.

## Laboratorio de alertas independiente

300 operaciones sintéticas con semilla 412. Cada decimoquinta operación es un evento de prueba. Los multiplicadores de referencia son 2, 4 o 6 en esos eventos y 1, 1, 1, 2, 3 o 4 en los demás, con selección uniforme entre las posiciones. El selector compara umbrales y muestra falsas alarmas y omisiones. La separación está incorporada al generador y no mide efectividad contra delitos reales.

## Desarrollo

Fede Factory generó la estructura inicial. El módulo de análisis, el tablero y las pruebas se desarrollaron para este proyecto. La versión anterior queda en el historial Git. Los archivos identificables de revisiones anteriores no se borran del historial al cambiar de versión.

# PEP Uruguay · 2.0

**¿Cómo se distribuyen los registros de personas políticamente expuestas entre las instituciones uruguayas?**

[English](README.en.md) · [Descargar tablero HTML](https://raw.githubusercontent.com/federicoramos67/Analisis-PEP-Uruguay/main/index.html) · [Datos agregados](muestra.json) · [Método en Python](analizar.py)

![Resumen de la distribución institucional](resumen.png)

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

La condición de PEP no indica actividad ilícita. No se estima la edad por cédula, no se asignan niveles de riesgo individual y no se vinculan personas con transacciones. Los campos de identificación se procesan en memoria para control de calidad. Solo se distribuyen agregados en esta versión. Revisá siempre las etiquetas antes de difundir una descarga nueva.

## Reproducción y comparación

Python 3.12, biblioteca estándar. Desde la carpeta del proyecto ejecutá uno de estos comandos.

    python ejecutar.py
    python ejecutar.py --actualizar
    python -m unittest discover -v

El primero usa el agregado guardado y el segundo consulta el CSV oficial. Ambos ejecutan pruebas, generan una carpeta nueva dentro de resultados, empaquetan y vuelven a probar el ZIP extraído. Las métricas corresponden al procesamiento local. El CSV cambia con el tiempo. La copia agregada permite recrear el tablero histórico, pero para repetir el control fila por fila se necesita el CSV con la misma huella.

Para comparar con un corte posterior del mismo recurso ejecutá lo siguiente cuando se haya actualizado la fuente.

    python analizar.py --actualizar --anterior muestra.json

La columna de cambio muestra diferencias de conteo por etiqueta. Altas, bajas, reclasificación y cambios de cobertura pueden producir el mismo saldo. El archivo histórico de 857 filas carece de fecha de corte confirmada y queda fuera de la comparación.

## Laboratorio de alertas independiente

300 operaciones sintéticas con semilla 412. Cada decimoquinta operación es un evento de prueba. Los multiplicadores de referencia son 2, 4 o 6 en esos eventos y 1, 1, 1, 2, 3 o 4 en los demás, con selección uniforme entre las posiciones. El selector compara umbrales y muestra falsas alarmas y omisiones. La separación está incorporada al generador y no mide efectividad contra delitos reales.

## Desarrollo

Fede Factory generó la estructura inicial. El módulo de análisis, el tablero y las pruebas se desarrollaron para este proyecto. La versión anterior queda en el historial Git. Los archivos identificables de revisiones anteriores no se borran del historial al cambiar de versión.

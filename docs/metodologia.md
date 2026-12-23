# PEP Uruguay 3.1 | Exposición institucional y remuneraciones

[**Explorar el tablero**](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) · [Datos agregados](../exposicion.json) · [Informe ejecutivo](../informe.pdf) · [English](../README.en.md)

Proyecto de investigación aplicada a la transparencia pública y prevención del lavado de activos.

Autor: [Federico Ramos](https://github.com/federicoramos67).

## Resultados del corte del 10/12/2026

- 5.595 registros de SENACLAFT; 5.594 identificadores distintos.
- 1.706 registros corresponden a denominaciones de dirección y conducción institucional; 1.392 a autoridades territoriales; 584 a magistratura judicial; 405 a representación legislativa.
- 1.043 filas (18,64 %) tienen referencia salarial por cargo; 1.172 (20,95 %) corresponden a ediles de juntas departamentales con régimen honorario documentado. En conjunto se caracterizaron 2.215 filas (39,59 %); quedan 3.380 pendientes. La cobertura se refiere a filas del listado, no a personas actualmente en funciones.
- 895 registros requieren revisión de su familia funcional y uno carece de cargo.

## Competencias institucionales

Seis grupos de cargos cuentan con referencias normativas de atribuciones institucionales. Se diferencia la ordenación primaria y secundaria de gastos (TOCAF arts. 27 y 29) de las competencias colectivas de los órganos legislativos y de control. Los registros corresponden al listado, no a titulares vigentes.

## Interpretación

El objetivo es estudiar el perfil funcional y económico de los cargos PEP, no calificar la conducta de sus titulares. La lista incluye funciones actuales y anteriores. No contiene ingresos efectivos, saldos, movimientos bancarios ni patrimonio. Las referencias salariales son brutas y los componentes varían entre instituciones. Los intervalos judiciales cubren ejemplos de escalas con convenio (enero) y sin convenio (julio), no representan rangos personales ni una escala uniforme a una única fecha.

La Ley 19.574, artículos [19](https://www.impo.com.uy/bases/leyes/19574-2017/19) y [20](https://www.impo.com.uy/bases/leyes/19574-2017/20), da el marco conceptual de debida diligencia. No se asigna un puntaje de riesgo individual ni se monitorean cuentas. No se publican nombres ni cédulas en las salidas de esta versión. Los datos crudos de revisiones antiguas permanecen en la historia previa de Git y deben revisarse aparte.

## Fuentes

- [Listado PEP oficial](https://catalogodatos.gub.uy/dataset/senaclaft-personas_expuestas_politicamente).
- [Presidencia: remuneraciones 2026](https://www.gub.uy/presidencia/institucional/remuneraciones/remuneraciones-2026).
- [MTSS: remuneraciones mensuales](https://www.gub.uy/ministerio-trabajo-seguridad-social/institucional/recursos-humanos/remuneraciones-mensuales-del-inciso).
- [Poder Judicial: estructura de remuneraciones](https://www.poderjudicial.gub.uy/transparencia/estructura-de-remuneraciones).

Cada referencia incluye un vínculo documental, periodo, denominación normalizada, alias aceptados y base remunerativa en exposicion.json. El sueldo no se estima para cargos genéricos cuyo organismo o escalafón no permiten distinguir una referencia.

- [Fiscalía: escala nominal](https://www.gub.uy/fiscalia-general-nacion/institucional/recursos-humanos/remuneraciones/escala-retribuciones-nominales).
- [Interior: remuneraciones](https://www.gub.uy/ministerio-interior/institucional/recursos-humanos/remuneraciones).
- CGN: instructivo aumento salarial 2026, referencia general para ministerios; vínculo directo en el JSON.
- [Constitución, art. 295](https://www.impo.com.uy/bases/constitucion/1967-1967/295): régimen honorario de las juntas.
- [TOCAF, art. 27](https://www.impo.com.uy/bases/tocaf2012/150-2012/27) y [art. 29](https://www.impo.com.uy/bases/tocaf2012/150-2012/29).

## Reproducción

Descargar el CSV original desde SENACLAFT; no versionarlo en el repositorio. Python 3.12, biblioteca estándar.

    python exposicion.py RUTA_CSV --salida resultados/v31
    python -m unittest test_exposicion -v

La huella del CSV debe coincidir con la publicada para reproducir el corte exacto. Las salidas contienen solo agregados y referencias salariales de cargos. El cruce usa alias revisados de forma explícita. Las familias funcionales son reglas textuales, no un organigrama jurídico ni niveles de riesgo.

## Próximos pasos

Ampliar los cruces a Parlamento, intendencias, empresas públicas; comprobar vigencia de cada escala y titularidad mediante fuentes oficiales; documentar competencias de decisión y administración de recursos con organigramas y normativa. No completar montos ausentes mediante estimaciones.

## Licencia

La licencia MIT cubre el código; las fuentes gubernamentales conservan sus términos correspondientes.

## Material visual

Los tres gráficos de la portada se generan directamente desde los datos agregados de la raíz del repositorio. No requieren el CSV identificable. Python 3.12 y Pillow:

```sh
python -m pip install Pillow
python generar_visuales.py
```

El generador utiliza Segoe UI; fuera de Windows se puede configurar `PEP_FONT_DIR` con la ruta a las fuentes correspondientes. Las cifras publicadas corresponden al corte documentado; al actualizar el recurso, revisar la vigencia temporal y la escala antes de republicar las imágenes.

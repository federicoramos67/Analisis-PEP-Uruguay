# Personas políticamente expuestas | Uruguay en datos

**¿Qué cargos aparecen en el listado oficial y qué sabemos de sus remuneraciones?** · [Federico Ramos](https://github.com/federicoramos67)

[**Tablero interactivo**](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) · [Informe ejecutivo (PDF)](informe.pdf) · [English](README.en.md)

![Resumen: 5.595 registros oficiales, 2.215 caracterizados, 39,6 % de cobertura documental](assets/resumen-ejecutivo.png)

## Hallazgos

De 5.595 registros, 1.043 tienen una referencia salarial asociada al cargo y 1.172 cuentan con un régimen honorario documentado. En los demás casos no se pudo establecer una referencia. Los datos permiten entender la estructura de los cargos, no conocer las cuentas bancarias de quienes los ocupan.

![Distribución funcional: 55,4 % de los registros en dirección institucional y autoridades territoriales](assets/distribucion-funcional.png)

![Escala de remuneraciones nominales en Fiscalía: 400 registros vinculados con siete referencias de cargos](assets/escala-fiscalia.png)

La investigación relaciona denominaciones de cargos con fuentes oficiales de remuneración y atribuciones institucionales. Los importes son referencias del cargo, no sueldos efectivos; el listado tampoco acredita titularidad vigente ni conductas ilícitas.

## Explorar el proyecto

| Entregable | Contenido |
|---|---|
| [Tablero interactivo](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) | Exploración y filtros por cargo e institución |
| [Informe ejecutivo](informe.pdf) | Resumen de resultados en PDF |
| [Metodología y fuentes](docs/metodologia.md) | Criterios de cruce, alcance y referencias oficiales |
| [Datos agregados](exposicion.json) | Resultados estructurados, fuentes y huella del CSV |
| [Código](exposicion.py) · [Pruebas](test_exposicion.py) | Pipeline reproducible en Python y 10 pruebas automatizadas |
| [Generador de gráficos](generar_visuales.py) | Visualizaciones reproducibles desde los agregados |

**Datos:** [SENACLAFT · Catálogo oficial de datos abiertos](https://catalogodatos.gub.uy/dataset/senaclaft-personas_expuestas_politicamente) · corte 10/12/2026. Código bajo [licencia MIT](LICENSE).

### Reproducir

Python 3.12. Descargar el CSV oficial y mantenerlo fuera del repositorio.

```sh
python exposicion.py RUTA_CSV --salida resultados/v31
python -m unittest test_exposicion -v
```

Los gráficos publicados se regeneran con Pillow desde `exposicion.json`; detalles en la [documentación](docs/metodologia.md).

Proyecto de análisis exploratorio de **Uruguay en datos**, realizado con Python y apoyo de IA. Interés profesional: transparencia pública y prevención de delitos financieros. [Otros estudios](https://github.com/federicoramos67/Financial-Crime-Analytics-Uruguay).

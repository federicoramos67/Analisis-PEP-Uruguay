# PEP Uruguay | Public data analysis

**Institutional exposure and public remuneration** · [Federico Ramos](https://github.com/federicoramos67)

[**Live dashboard**](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) · [Executive report (PDF, Spanish)](informe.pdf) · [Español](README.md)

![Executive summary: 5,595 official records; 2,215 characterized, 39.6% documented coverage](assets/resumen-ejecutivo.png)

## Findings

![Functional distribution: 55.4% of records in institutional leadership and territorial authorities](assets/distribucion-funcional.png)

![Public prosecution office: 400 records linked to seven official nominal compensation references](assets/escala-fiscalia.png)

The official dataset contains 5,595 records as of December 10, 2026. 1,043 have role-based compensation references, 1,172 have a documented honorary regime and 3,380 remain uncharacterized. These are not actual individual earnings, current appointments or evidence of wrongdoing.

[Methodology and sources (Spanish)](docs/metodologia.md) · [Aggregate data](exposicion.json) · [Analysis pipeline](exposicion.py) · [Tests](test_exposicion.py) · [Chart generator](generar_visuales.py)

Python 3.12: run `python exposicion.py PATH_TO_OFFICIAL_CSV --salida resultados/v31` and `python -m unittest test_exposicion -v`. Do not commit the raw dataset.

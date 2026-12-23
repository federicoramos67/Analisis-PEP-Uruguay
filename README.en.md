# PEP Uruguay 3.1

[Live dashboard](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) · [Spanish documentation](README.md)

Author: [Federico Ramos](https://github.com/federicoramos67).

The December 10, 2026 official PEP dataset contains 5,595 records. 1,043 records (18.64%) are linked to documented public compensation references by institution and role, not to actual individual earnings. A further 1,172 records correspond to honorary departmental board positions (Constitution art. 295); 3,380 remain uncharacterized. Institutional powers are documented separately, distinguishing collective competences from individual powers. Judicial examples refer to distinct pay scales and dates. The data do not reveal bank transactions, wealth or wrongdoing. No individual risk scores are produced. The dashboard and outputs contain only aggregates and position references.

Reproduce: python exposicion.py PATH_TO_OFFICIAL_CSV --salida resultados/v31. The raw file must not be committed. Run python -m unittest test_exposicion -v.

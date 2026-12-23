# PEP Uruguay 3.0

[Live dashboard](https://federicoramos67.github.io/Analisis-PEP-Uruguay/) · [Spanish documentation](README.md)

The December 10, 2026 official PEP dataset contains 5,595 records. 596 records (10.65%) are linked to documented public compensation references by institution and role, not to actual individual earnings. The remaining 4,999 records are not linked. Judicial examples refer to distinct pay scales and dates. The data do not reveal bank transactions, wealth or wrongdoing. No individual risk scores are produced. The dashboard and outputs contain only aggregates and position references.

Reproduce: python exposicion.py PATH_TO_OFFICIAL_CSV --salida resultados/v3. The raw file must not be committed. Run python -m unittest test_exposicion -v.

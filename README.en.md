# PEP Uruguay · Institutional distribution

[Español](README.md) · [Official SENACLAFT CSV resource and data licence](https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/resource/fdb17214-13a8-4604-acec-b11a1c612957)

Open index.html locally. The Spanish dashboard covers 5,595 records in the December 10, 2026 snapshot. The three largest institution labels account for 1,452 records (25.95%). The denominator is the list, not government staffing. The analysis found 5,594 distinct identifiers, one missing role and no duplicate full rows. The optional MTSS spelling correction reduces 124 labels to 123.

Run python ejecutar.py with Python 3.12 to reproduce the aggregate dashboard and package. Add --actualizar to process the latest official CSV in memory. New releases can differ. Only aggregated outputs are included in this version. Old Git revisions retain the previous data. The source is distributed under Uruguay’s Open Government Data Licence. Code is MIT licensed.

PEP status does not imply wrongdoing. No personal risk scores are produced. The alert simulator uses 300 fictional observations with 20 injected events, entirely separate from the PEP list. Its results cannot be used to infer fraud or validate a production monitoring policy.

## Advanced lab

[Aggregate SQL analysis](analisis.html), [executive report](informe.pdf), [video demo](demo.mp4). DuckDB groups labels by textual rules; the historical archive contains 857 rows but has no verified official reporting date. An independent synthetic benchmark uses 2,000 calibration and 4,000 evaluation observations; it is not a real AML model. Run python ejecutar.py --avanzado after installing requirements-avanzado.txt.

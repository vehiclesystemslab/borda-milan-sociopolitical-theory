# Reproducibility / Reproducibilidad — FM-01–FM-05 v2.0

Companion computational material to Borda Milan's Sociopolitical Theory, bilingual book v1.2, [DOI 10.5281/zenodo.24804628](https://doi.org/10.5281/zenodo.24804628).

## English

These are the original Python modules, test scripts and result records extracted from the verified FM v2.0 archives, not a new implementation. The duplicated FM-01–FM-04 files in FM05/base are identical to the corresponding files in FM01-04. No scientific source code was modified.

| File | Purpose |
| --- | --- |
| FM01-04/fm01_02.py | Typed relational graph, qualitative states, feasible plans and functional dependence |
| FM01-04/fm03.py | Pure structural and lifecycle operators |
| FM01-04/fm04.py | Conditional transition alternatives with explicit unresolved and rejected cases |
| FM05/fm05.py | Structural memory, exact state equivalence, finite transition graphs, closed classes and possible vs inevitable entry |
| FM01-04/test_refundacion.py | 20 original local checks |
| FM05/test_fm05.py | 16 original local checks |
| resultados.json and resultados_FM05.json | Original machine-readable results, regenerated without changing their contents |

### Run from the repository root

Python 3.10 or later; only the standard library is required. The pre-publication rerun used Python 3.13.5. Neither suite needs an API key, network, external data, or a paid service.

```sh
python -B reproducibility/FM01-04/test_refundacion.py
python -B reproducibility/FM05/test_fm05.py
```

Expected first lines: `PASS_LOCAL 20/20` and `PASS_LOCAL 16/16`. The scripts also write their respective JSON results beside the test scripts; run them in a writable checkout. The rerun preserved the original JSON bytes.

On systems with sha256sum, verify the files from the repository root:

```sh
cd reproducibility
sha256sum -c SHA256SUMS.txt
```

Use LF line endings for byte-level verification (for example, clone with core.autocrlf disabled). The checksums cover 13 file paths, including the five identical copies used by FM05/base.

### Scope

The tests exercise formal witnesses in declared finite qualitative models. They distinguish feasible alternatives from actual use, explicit uncertainty from exclusion, active relations from structural memory, and possible entry into a closed class from inevitable entry. They do not constitute historical reconstruction, calibrated numerical prediction, comprehensive empirical validation, or a proof of every possible model. Completeness and stationarity for finite recurrence analysis are assumptions that must be justified for each model. The theoretical scope, unified hypothesis, historical corpus and qualitative H10 are defined by the published book, not by earlier archive labels.

## Español

Estos son los módulos Python, pruebas y registros de resultados originales extraídos de los archivos FM v2.0 verificados. No son una implementación nueva. La base duplicada de FM05/base es idéntica a sus archivos correspondientes de FM01-04. No se modificó el código científico.

FM-01/02 representa el grafo relacional tipado, sus estados cualitativos, planes factibles y dependencias funcionales. FM-03 aplica operadores puros; FM-04 genera alternativas de transición condicional, separando casos indeterminados o rechazados; FM-05 estudia memoria estructural, equivalencia de estados y recurrencia en modelos finitos declarados.

Para reproducir las pruebas, utiliza Python 3.10 o posterior y ejecuta desde la raíz los dos comandos de la sección anterior. La comprobación local previa a la publicación se realizó con Python 3.13.5: 20/20 y 16/16. Los JSON se regeneraron sin cambios de bytes. No se necesitan dependencias externas, credenciales ni conexión de red. Los 13 archivos del manifiesto se verifican con SHA-256; las cinco copias de la base son idénticas.

El alcance de las pruebas es la consistencia de testigos formales abstractos bajo condiciones declaradas, no una demostración empírica integral de la historia ni una predicción cuantitativa de H10. Se conserva la hipótesis unificada y la prospectiva cualitativa de la edición v1.2 del libro. Para el análisis de recurrencia se deben justificar las condiciones de completitud y estacionariedad.

## Provenance / Procedencia

The original archives are preserved locally. Their SHA-256 identifiers are:

- VSL_FM01_04_refundacion_v2_0.zip: `4ef9315dec2681d01802d7295f0e2af26fc69cc1309fbcdc71ed64207fbe11c3`
- VSL_FM05_cualitativo_v2_0.zip: `ed1f67697c8199327f025e3b964173fe56b7c594014d892c90f8ff2adb831de7`

The two original internal manifests were verified (7 and 13 listed entries). This repository publishes the selected executable sources, original tests and their results, plus this new bilingual guide and a path-level manifest; it does not reproduce every internal historical archive document. The earlier archive READMEs, drafts and editorial notes are retained privately as provenance, not as current theoretical claims.

The books and their license are documented in [PUBLICATION.md](../PUBLICATION.md). No separate software reuse license has been granted in this repository; public access to the source does not itself create such a license. No external peer review is claimed.

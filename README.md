# Did my RAG change hurt retrieval, answers, or neither?

[![Demo](https://github.com/orridian/osel-rag-regression-demo/actions/workflows/demo.yml/badge.svg)](https://github.com/orridian/osel-rag-regression-demo/actions/workflows/demo.yml)

Compare two retrieval setups on the same questions with two scores per question. It uses [osel](https://github.com/orridian/osel), which runs on your computer: no account, no API key, no telemetry.

> The scores are **simulated**. `make_data.py` made them; no search system was run.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/orridian/osel-rag-regression-demo
cd osel-rag-regression-demo
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**1. Import both files, with two scores per question.**

```bash
osel import scores old.csv --score recall_at_5 --score answer_correct -o a.json
osel import scores new.csv --score recall_at_5 --score answer_correct -o b.json
```

**2. Compare them.**

```bash
osel compare a.json b.json --paired-method auto
```

**3. Use it as a gate. Two scores are tested, so the p-values are corrected.**

```bash
osel check --baseline a.json --current b.json --tolerance 0 --require-ci --paired-method auto --p-adjust holm
```

## Use your own results

Write one row per question with your own columns. If your system gives different answers each time, run it several times: one pair of runs cannot separate that noise from the change.

Problems or questions: [osel issues](https://github.com/orridian/osel/issues).
Security problems: use GitHub's private vulnerability reporting on the osel repository.

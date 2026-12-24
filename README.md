# E-Healthcare System · Synthetic Analytics Lab
A **new reconstruction of a lost academic project idea**, not recovered original source code. This teaching app demonstrates a full-stack ML inference workflow with invented numbers and an interactive dashboard.

**No clinical use.** The classifier learns an arbitrary mathematical boundary on synthetic data. It does not predict overdose, illness, or patient risk. Do not enter personal or medical information. This is a local demo, not a production system.

## Features
- Django form with validated synthetic features
- Reproducible scikit-learn logistic regression
- Dashboard metrics and persistent SQLite sample history
- Adaptive layout, semantic labels and keyboard-accessible controls
- Resettable local demo data, CSRF-protected POST actions, regression tests

## Architecture
```
browser form -> Django validation -> cached synthetic classifier
            -> Django model -> SQLite -> dashboard and sample history
```

## Run locally (Python 3.11+)
```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell alternative: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000.

Enter any made-up signals in [0,1]. A deterministic synthetic training set drives two invented classes, A and B. Store only these synthetic examples. Use "Clear demo history" to reset the local database.

## Test
```bash
python manage.py check
python manage.py test
```

## Project layout
- config/ — Django settings and routes
- dashboard/classifier.py — fixed-seed synthetic training and validation
- dashboard/models.py — persisted demo records
- dashboard/forms.py and views.py — validation and request handling
- dashboard/templates/ and static/ — accessible dashboard
- dashboard/tests.py — behavioral tests

## Limitations
No real patient records, clinical validation, medical recommendations, user accounts, clinical model performance claims, or production deployment. The local SQLite log is shared within this local process and has no users; do not expose it to others. The built-in development secret key is for localhost only. A secure production deployment would need separate configuration and a security review. This reconstruction uses SQLite for a simple self-contained setup, not the lost project's original database.

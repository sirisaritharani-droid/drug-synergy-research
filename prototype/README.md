# Drug Synergy Prediction — Beginner Starter

IMPORTANT: all CSV files in data/raw are SYNTHETIC/FAKE data for learning.
They are not real biological measurements and must not be presented as research results.

Workflow:
IC50 → Sensitive/Resistant → DRS → Drug-pair features → ML → Synergy prediction

Run in VS Code:
1. python -m venv venv
2. Activate the environment
3. pip install -r requirements.txt
4. python src/01_preprocess.py
5. python src/02_build_drs.py
6. python src/03_train_model.py

First understand the code and output. Later we will replace the fake data with real DrugComb, LINCS and GDSC data and build the web application.

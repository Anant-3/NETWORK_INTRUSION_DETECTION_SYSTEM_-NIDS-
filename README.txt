NETWORK INTRUSION DETECTION SYSTEM — PROJECT PACKAGE
====================================================

FILES
-----
NIDS_Major_Project_CatBoost_LightGBM_XGBoost.ipynb : Complete Google Colab notebook.
app.py                                              : Streamlit dashboard source.
requirements.txt                                    : Python dependencies.
Professional_Project_Report.md                      : Project report.

GOOGLE COLAB
------------
1. Open https://colab.research.google.com/
2. Upload/open the .ipynb notebook.
3. Run cells from top to bottom.
4. When prompted, upload LSNM2024 Dataset.zip.
5. The notebook inspects CSVs, samples each CSV (default 20,000 rows/file),
   performs EDA/preprocessing, trains CatBoost/LightGBM/XGBoost, tunes them,
   evaluates the untouched test split, and exports artifacts.
6. Download nids_artifacts.zip at the end of the notebook.

DASHBOARD
---------
Extract nids_artifacts.zip. Copy app.py, nids_model.joblib and model_info.json
into one folder. Install requirements and run:
    pip install -r requirements.txt
    streamlit run app.py

DATA LABELS
-----------
Benign folder => normal (0)
Malicious/<attack-family> => attack (1)
Attack family is retained for EDA only, not used as a predictor.

IMPORTANT
---------
The notebook samples large CSVs to control Colab RAM. It inventories PCAP files
but does not parse them. Training accuracy is shown as a diagnostic; use test
metrics and preferably capture-wise external testing for honest generalization.

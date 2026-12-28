import streamlit as st
import pandas as pd
import numpy as np
import joblib, json
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

st.set_page_config(page_title="NIDS Security Analytics", page_icon="🛡️", layout="wide")
st.title("🛡️ Network Intrusion Detection System")
st.caption("CatBoost / LightGBM / XGBoost • Packet-metadata binary classifier")
@st.cache_resource
def load_assets():
    model = joblib.load("nids_model.joblib")
    with open("model_info.json") as f: info = json.load(f)
    return model, info
try:
    model, info = load_assets()
except Exception:
    st.error("Place nids_model.joblib and model_info.json beside app.py (downloaded from Colab).")
    st.stop()
st.sidebar.header("Model")
st.sidebar.write("Selected:", info.get("model_name","NIDS model"))
uploaded = st.file_uploader("Upload packet-feature CSV", type=["csv"])
if uploaded:
    data = pd.read_csv(uploaded)
    st.write(f"{len(data):,} rows × {len(data.columns)} columns")
    st.dataframe(data.head(20), use_container_width=True)
    if st.button("Run detection", type="primary"):
        expected = info["features"]
        missing = [c for c in expected if c not in data.columns]
        if missing:
            st.error("Missing required features: " + ", ".join(missing[:20]))
        else:
            pred = model.predict(data[expected]).astype(int)
            prob = model.predict_proba(data[expected])[:,1]
            result = data.copy()
            result["prediction"] = np.where(pred==1,"ATTACK","NORMAL")
            result["attack_probability"] = prob
            c1,c2,c3 = st.columns(3)
            c1.metric("Packets analysed",f"{len(result):,}")
            c2.metric("Predicted attacks",f"{(pred==1).sum():,}")
            c3.metric("Predicted normal",f"{(pred==0).sum():,}")
            st.dataframe(result,use_container_width=True)
            st.download_button("Download predictions",result.to_csv(index=False).encode(),
                               "nids_predictions.csv","text/csv")
            if "target" in data:
                yt=data["target"].astype(int)
                a,b,c,d=st.columns(4)
                a.metric("Accuracy",f"{accuracy_score(yt,pred):.4f}")
                b.metric("Precision",f"{precision_score(yt,pred,zero_division=0):.4f}")
                c.metric("Recall",f"{recall_score(yt,pred,zero_division=0):.4f}")
                d.metric("F1",f"{f1_score(yt,pred,zero_division=0):.4f}")
                st.text(classification_report(yt,pred,target_names=["Normal","Attack"],zero_division=0))
                st.write(pd.DataFrame(confusion_matrix(yt,pred),
                    index=["Actual Normal","Actual Attack"],
                    columns=["Predicted Normal","Predicted Attack"]))
else:
    st.info("Upload a CSV with the engineered feature columns used during model training.")
    st.caption("This dashboard accepts CSV feature tables, not raw PCAP files.")

import math
import pickle
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Fake News & Clickbait Detector", page_icon="🔍", layout="wide")
MODEL_DIR = Path(__file__).parent.parent / "models"

@st.cache_resource
def load_models():
    files={
        "title":"title_model.pkl",
        "article":"text_model.pkl",
        "clickbait":"clickbait_model.pkl",
    }
    loaded={}
    for name, filename in files.items():
        path=MODEL_DIR/filename
        if not path.exists():
            raise FileNotFoundError(f"Missing {path}. Keep the models folder beside app.py.")
        with path.open("rb") as f:
            loaded[name]=pickle.load(f)
    return loaded
 

TITLE_ARTICLE_LABELS={"0":"FAKE","1":"REAL","fake":"FAKE","real":"REAL"}
CLICKBAIT_LABELS = {
    "0":"REAL","1":"FAKE","not clickbait":"REAL","non-clickbait":"REAL","clickbait":"FAKE","real":"REAL","fake":"FAKE",
}


def predict():



def gauge():


def detector_card():
  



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
CLICKBAIT_LABELS = {"0":"NOT CLICKBAIT","1":"CLICKBAIT","not clickbait":"NOT CLICKBAIT","non-clickbait":"NOT CLICKBAIT","clickbait":"CLICKBAIT","real":"NOT CLICKBAIT","fake":"CLICKBAIT",}

def predict(model,text,model_name):
    prediction=model.predict([text])[0]
    mapping=(
        CLICKBAIT_LABELS
        if model_name=="clickbait"
        else TITLE_ARTICLE_LABELS
    )
    key=str(prediction).strip().lower()
    if key not in mapping:
        raise ValueError(f"Unknown model label: {prediction}")
    verdict=mapping[key]
    if not hasattr(model, "predict_proba"):
        raise ValueError("Model does not support probability prediction.")
    probabilities=model.predict_proba([text])[0]
    classes=list(model.classes_)
    index=list(classes).index(prediction)
    confidence=float(probabilities[index])*100
    return verdict,confidence

def gauge(confidence,verdict):
    confidence=max(0,min(100,float(confidence)))

    if verdict=="REAL" or verdict=="NOT CLICKBAIT":
        color_stops=[
            (0, "#DC2626"),
            (0.5, "#FACC15"),
            (1, "#16A34A")
        ]
    else:
        color_stops=[
            (0, "#16A34A"),
            (0.5, "#FACC15"),
            (1, "#DC2626")
        ]

    fig=go.Figure(go.Indicator(
        mode="gauge+number",
        value=confidence,
        number={
            "suffix":"%",
            "font":{"size": 38, "color": "white"}
        },
        title={
            "text":f"{verdict} CONFIDENCE",
            "font":{"size": 17, "color": "white"}
        },
        gauge={
            "axis": {
                "range":[0, 100],
                "visible":False,
                "showticklabels":False,
                "ticks":"",
                "ticklen":0
            },
            "bar":{
                "color":"white",
                "thickness":0.28
            },
            "bgcolor":"rgba(128,128,128,0.10)",
            "steps":[
                {
                    "range":[0, 100],
                    "color":"rgba(128,128,128,0.08)"
                }
            ],
            "borderwidth": 0
        }
    ))
    if confidence<=50:
        start=color_stops[0][1]
        end=color_stops[1][1]
        ratio=confidence/50
    else:
        start=color_stops[1][1]
        end=color_stops[2][1]
        ratio=(confidence-50)/50

    def hex_to_rgb(hex_color):
        return tuple(
            int(hex_color[i:i+2],16)
            for i in (1,3,5)
        )
    rgb1=hex_to_rgb(start)
    rgb2=hex_to_rgb(end)
    rgb=tuple(
        int(rgb1[i] + (rgb2[i] - rgb1[i]) * ratio)
        for i in range(3)
    )
    dynamic_color=f"rgb({rgb[0]},{rgb[1]},{rgb[2]})"
    fig.data[0].gauge.bar.color=dynamic_color
    fig.update_layout(
        height=250,
        margin=dict(l=20,r=20,t=55,b=15),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color":"white"}
    )
    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False}
    )
def detector_card(title,key,model,placeholder,height):
    with st.container(border=True):
        st.subheader(title)
        with st.form(key=f"{key}_form"):
            text=st.text_area("Enter text",placeholder=placeholder,height=height)
            button_text = {"title":"Title Analysis","article": "Article Analysis","clickbait": "Clickbait Analysis"}
            submitted = st.form_submit_button(button_text[key],width="stretch")
        if submitted:
            if not text.strip():
                st.warning("Please enter some text.")
                st.session_state.pop(f"{key}_result",None)
            else:
                try:
                    st.session_state[f"{key}_result"]=predict(model,text.strip(),key)
                except Exception as e:
                    st.error(f"Prediction error:{e}")
        result=st.session_state.get(f"{key}_result")
        if result:
            verdict,confidence=result
            st.divider()
            st.markdown("**Detection result**")
            if key == "clickbait":
               if verdict == "NOT CLICKBAIT":
                 st.success("NOT CLICKBAIT")
               else:
                 st.error("CLICKBAIT")
            else:
              if verdict == "REAL":
                 st.success("REAL")
              else:
                 st.error("FAKE")
            if confidence is not None and math.isfinite(confidence):
                gauge(confidence,verdict)
            else:
                st.info("This model does not provide a probability score.")

st.title("🔍 Fake News & Clickbait Detector")
st.write("Here it can detect Article,Title and Clickbait")
try:
    models = load_models()
except Exception as e:
    st.error(f"Could not load models: {e}")
    st.stop()

c1, c2, c3 = st.columns(3, gap="large")
with c1:
    detector_card("📰 Title Detection","title",models["title"],"Enter a news headline...",160)
with c2:
    detector_card("📄 Article Detection", "article", models["article"],"Paste a complete news article...",260)
with c3:
    detector_card("🚨 Clickbait Detection", "clickbait", models["clickbait"],"Enter a headline...",160)
st.divider()
from html.parser import HTMLParser
from importlib import import_module
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent


class VisibleTextParser(HTMLParser):
    """Keep readable text while removing HTML tags."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def extract_visible_text(value):
    parser = VisibleTextParser()
    parser.feed(str(value or ""))
    return " ".join(" ".join(parser.parts).split())


@st.cache_resource
def load_artifacts():
    phishing_model = joblib.load(
        PROJECT_ROOT / "models" / "phishing_email_classifier.joblib"
    )

    authorship_bundle = joblib.load(
        PROJECT_ROOT / "models" / "human_llm_classifier.joblib"
    )

    feature_extractor = import_module(
        "phishing_detector.05_extract_features"
    )

    return phishing_model, authorship_bundle, feature_extractor


st.set_page_config(
    page_title="Email Classification Research Demo",
    page_icon="✉️",
    layout="centered",
)

st.title("Email Classification Research Demo")
st.caption(
    "Two separate research models: phishing vs. legitimate, "
    "and human vs. LLM authorship."
)
st.warning(
    "Research demo only. Predictions can be wrong. Use fictional or "
    "approved sample text; do not enter real credentials or sensitive emails."
)

try:
    phishing_model, authorship_bundle, feature_extractor = load_artifacts()
    authorship_model = authorship_bundle["model"]
    feature_columns = authorship_bundle["feature_columns"]
except Exception as exc:
    st.error(f"Could not load the models or feature extractor: {exc}")
    st.stop()


phishing_tab, authorship_tab = st.tabs(
    ["Phishing classification", "Human vs. LLM analysis"]
)


with phishing_tab:
    st.subheader("Phishing vs. legitimate")
    st.write(
        "This model uses the subject and visible body text. "
        "Label 0 means legitimate; label 1 means phishing."
    )

    with st.form("phishing_form"):
        subject = st.text_input("Email subject")
        body = st.text_area("Email body", height=220)
        phishing_submitted = st.form_submit_button("Analyze email")

    if phishing_submitted:
        visible_body = extract_visible_text(body)
        email_text = f"{subject or ''} {visible_body}".strip()

        if not email_text:
            st.info("Enter a subject or body first.")
        else:
            prediction = int(phishing_model.predict([email_text])[0])
            label = {0: "Legitimate", 1: "Phishing"}[prediction]
            st.info(f"Model prediction: **{label}**")


with authorship_tab:
    st.subheader("Human-written vs. LLM-generated")
    st.write(
        "This model predicts the Dataset 2 authorship label. "
        "Its examples are phishing emails, so this is not a phishing detector."
    )

    with st.form("authorship_form"):
        email_text = st.text_area(
            "Email text",
            height=220,
            help="Use the same text format that the feature extractor was designed for.",
        )
        authorship_submitted = st.form_submit_button("Analyze authorship")

    if authorship_submitted:
        if not email_text.strip():
            st.info("Enter email text first.")
        else:
            try:
                features = feature_extractor.extract_features(email_text)

                missing_features = [
                    name for name in feature_columns if name not in features
                ]

                if missing_features:
                    st.error(
                        "The extractor did not return these required features: "
                        + ", ".join(missing_features)
                    )
                else:
                    model_input = pd.DataFrame(
                        [{name: features[name] for name in feature_columns}]
                    )
                    model_input = model_input.apply(
                        pd.to_numeric,
                        errors="coerce",
                    )

                    values = model_input.to_numpy(dtype=float)
                    if not np.isfinite(values).all():
                        st.error(
                            "Feature extraction returned a missing or "
                            "non-finite value."
                        )
                    else:
                        prediction = authorship_model.predict(model_input)[0]
                        st.info(
                            f"Model prediction: **{str(prediction).upper()}**"
                        )

                        with st.expander("View extracted features"):
                            st.dataframe(
                                model_input.T.rename(
                                    columns={0: "Value"}
                                ),
                                use_container_width=True,
                            )

            except Exception as exc:
                st.error(f"Feature extraction or prediction failed: {exc}")
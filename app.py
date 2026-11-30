"""Interactive research showcase for the phishing and authorship models."""

# Standard-library helpers for paths, HTML parsing, and importing the extractor.
from html.parser import HTMLParser
from importlib import import_module
import os
from pathlib import Path

# Third-party tools used by the saved models and Streamlit interface.
import joblib
import numpy as np
import pandas as pd
import streamlit as st


# Resolve files relative to this app.py, so deployment does not depend on the
# server's current working directory.
PROJECT_ROOT = Path(__file__).resolve().parent


class VisibleTextParser(HTMLParser):
    """Collect text between HTML tags, matching Dataset 1 preprocessing."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def extract_visible_text(value):
    """Remove HTML tags and normalize whitespace in the email body."""
    parser = VisibleTextParser()
    parser.feed(str(value or ""))
    return " ".join(" ".join(parser.parts).split())


@st.cache_resource
def load_artifacts():
    """Load trained pipelines and the feature extractor once per app process."""
    phishing_model = joblib.load(
        PROJECT_ROOT / "models" / "phishing_email_classifier.joblib"
    )

    authorship_bundle = joblib.load(
        PROJECT_ROOT / "models" / "human_llm_classifier.joblib"
    )
    authorship_model = authorship_bundle["model"]
    feature_columns = authorship_bundle["feature_columns"]

    # The module name begins with digits, so import it by its string name.
    feature_extractor = import_module("phishing_detector.05_extract_features")

    return phishing_model, authorship_model, feature_columns, feature_extractor


def render_styles():
    """Add a small visual system so the app feels like a guided research site."""
    st.markdown(
        """
        <style>
        .block-container {max-width: 1180px; padding-top: 2rem; padding-bottom: 4rem;}
        .hero {
            padding: 1.5rem 1.8rem; border-radius: 20px; margin: .2rem 0 1rem;
            background: radial-gradient(circle at 85% 15%, #1f766e 0, transparent 34%),
                        linear-gradient(125deg, #101a2d, #13293a 65%, #123b42);
            border: 1px solid rgba(120, 230, 210, .25);
        }
        .eyebrow {color:#75e5d1; text-transform:uppercase; letter-spacing:.16em;
                   font-size:.76rem; font-weight:700;}
        .hero h1 {color:#f5f8ff; font-size:clamp(1.7rem, 3.2vw, 2.65rem);
                  line-height:1.12; margin:.45rem 0 .55rem;}
        .hero p {color:#cfdae8; font-size:1rem; max-width:850px; margin:0;}
        .section-kicker {color:#14877f; font-size:.75rem; text-transform:uppercase;
                         letter-spacing:.14em; font-weight:800; margin-bottom:.2rem;}
        .small-note {color:#748094; font-size:.88rem;}
        div[data-testid="stMetric"] {background:#f7fafc; padding:1rem 1.15rem;
            border:1px solid #e4eaf0; border-radius:16px;}
        div[data-testid="stTabs"] button {font-weight:650;}
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_project_tour():
    """Give a short, skimmable explanation, with details collapsed by default."""
    st.header("What this project is about")
    st.write(
        "We explore how generative AI may change phishing and what layered defenses "
        "can reduce risk. Start with the live demo; open these short sections if you want the story behind it."
    )

    with st.expander("The project in three steps"):
        st.markdown(
            "**1 · Study the data** — audit labels, document limits, and keep the two datasets separate.\n\n"
            "**2 · Build and evaluate** — train two models for different questions and inspect their errors.\n\n"
            "**3 · Explain and defend** — present results alongside practical layers of organizational defense."
        )

    with st.expander("Why are there two models?"):
        first, second = st.columns(2)
        with first:
            st.markdown("**Phishing model**")
            st.write("Predicts phishing or legitimate from subject and visible body text.")
            st.caption("Dataset 1 · 0 = legitimate · 1 = phishing")
        with second:
            st.markdown("**Authorship model**")
            st.write("Predicts human or LLM authorship labels among phishing examples.")
            st.caption("Dataset 2 · not a phishing verdict")

    with st.expander("How we built and evaluated them"):
        st.markdown(
            """
            - Dataset 1: **98.9%** mean five-fold accuracy; phishing precision **99.3%** and recall **98.6%**.
            - Dataset 2: **93.7%** mean grouped five-fold accuracy for human vs. LLM labels.
            - These scores describe the reviewed datasets and evaluation setup; they do not guarantee performance on new email.

            **Code map:** `notebooks/` contains the analyses, `phishing_detector/05_extract_features.py` builds Dataset 2 features, `models/` holds the saved models, and `app.py` runs this demo.
            """
        )

    with st.expander("Cybersecurity concepts in this project"):
        st.markdown(
            "**Phishing** uses impersonation to prompt unsafe actions. **Spear-phishing** targets a particular person or group. "
            "**Layered defense** combines email security, strong authentication, reporting, user awareness, and incident response. "
            "The demo only analyzes text; it does not inspect authentication records, attachments, or live links."
        )

    with st.expander("Browse the project README files"):
        readme_files = find_project_readmes()
        if not readme_files:
            st.info("No README files were found in the project folders yet.")
        else:
            selected_readme = st.selectbox(
                "Choose a README",
                readme_files,
                format_func=lambda path: path.relative_to(PROJECT_ROOT).as_posix(),
                key="project_readme_selection",
            )
            readme_text = selected_readme.read_text(encoding="utf-8", errors="replace")
            relative_path = selected_readme.relative_to(PROJECT_ROOT).as_posix()
            github_url = (
                "https://github.com/bhushannakhate/phishing-project/blob/main/"
                + relative_path
            )
            st.link_button("Open this README on GitHub", github_url)
            st.markdown(readme_text)


def find_project_readmes():
    """Find text README files, skipping Git internals, environments, and raw data."""
    found = []
    skipped_directories = {
        ".git", ".venv", "venv", "__pycache__", ".idea", "external"
    }
    supported_suffixes = {"", ".md", ".markdown", ".rst", ".txt"}

    for current_root, directories, filenames in os.walk(PROJECT_ROOT):
        directories[:] = [
            directory
            for directory in directories
            if directory not in skipped_directories and not directory.startswith(".")
        ]
        for filename in filenames:
            path = Path(current_root) / filename
            if filename.lower().startswith("readme") and path.suffix.lower() in supported_suffixes:
                found.append(path)

    return sorted(
        found,
        key=lambda path: path.relative_to(PROJECT_ROOT).as_posix().lower(),
    )


def show_model_demo():
    """Collect one sample email and display the two independent predictions."""
    st.header("Try the research demo")
    st.write("Use fictional or approved sample text. The two results answer different questions.")
    st.warning(
        "Research demonstration only. Do not enter real credentials, confidential messages, "
        "or sensitive personal information. Predictions can be wrong."
    )

    with st.form("combined_analysis_form"):
        subject = st.text_input("Email subject", placeholder="Example: Account notice")
        body = st.text_area(
            "Email body",
            height=220,
            placeholder="Paste fictional or approved sample text here…",
        )
        submitted = st.form_submit_button("Analyze with both models", type="primary", width="stretch")

    if not submitted:
        st.info("Enter a sample above, then run the analysis to see the two separate outputs.")
        return
    if not subject.strip() and not body.strip():
        st.warning("Enter a subject or body first.")
        return

    # Load the models only after the user requests an analysis. This keeps the
    # navigation, slide deck, and project overview responsive during startup.
    try:
        with st.spinner("Loading models and preparing the feature extractor…"):
            (
                phishing_model,
                authorship_model,
                feature_columns,
                feature_extractor,
            ) = load_artifacts()
    except Exception as exc:
        st.error(f"Could not load the models or feature extractor: {exc}")
        return

    phishing_text = f"{subject or ''} {extract_visible_text(body)}".strip()
    result_cols = st.columns(2)

    with result_cols[0]:
        with st.container(border=True):
            st.markdown("### 1 · Phishing classification")
            st.caption("Dataset 1 · label 0 = legitimate · label 1 = phishing")
            try:
                prediction = int(phishing_model.predict([phishing_text])[0])
                label = {0: "Legitimate", 1: "Phishing"}[prediction]
                if prediction == 1:
                    st.error(f"Model prediction: **{label}**")
                else:
                    st.success(f"Model prediction: **{label}**")
                st.caption("This is a text classifier, not a complete email security inspection.")
            except Exception as exc:
                st.error(f"Phishing model error: {exc}")

    with result_cols[1]:
        with st.container(border=True):
            st.markdown("### 2 · Human vs. LLM analysis")
            st.caption("Dataset 2 · both groups contain phishing examples")
            if not body.strip():
                st.warning("Enter a body so the feature extractor can run.")
                return
            try:
                features = feature_extractor.extract_features(body)
                missing = [name for name in feature_columns if name not in features]
                if missing:
                    st.error("Missing required features: " + ", ".join(missing))
                    return

                model_input = pd.DataFrame(
                    [{name: features[name] for name in feature_columns}]
                ).apply(pd.to_numeric, errors="coerce")
                values = model_input.to_numpy(dtype=float)
                if not np.isfinite(values).all():
                    st.error("The feature extractor returned a missing or non-finite value.")
                    return

                prediction = str(authorship_model.predict(model_input)[0]).upper()
                st.info(f"Dataset label prediction: **{prediction}**")
                st.caption("Interpret this only in the context of Dataset 2 and its phishing examples.")
                with st.expander("See the 17 extracted features"):
                    st.dataframe(
                        model_input.T.rename(columns={0: "Value"}),
                        width="stretch",
                    )
            except Exception as exc:
                st.error(f"Feature extraction or authorship prediction failed: {exc}")


def show_research_library():
    """Preview presentation slides and provide the research documents."""
    docs_folder = PROJECT_ROOT / "docs"
    st.header("Research library")
    st.write("Use the slide controls to move through the deck, or download a project document.")

    slide_files = sorted(
        (docs_folder / "slide_previews").glob("slide-*.png"),
        key=lambda path: int(path.stem.split("-")[-1]),
    ) if (docs_folder / "slide_previews").is_dir() else []

    st.subheader("Presentation preview")
    if slide_files:
        # Clamp the stored index before drawing controls; this also recovers
        # safely if an older app session retained an out-of-range value.
        if "slide_index" not in st.session_state:
            st.session_state.slide_index = 0
        st.session_state.slide_index = min(
            max(int(st.session_state.slide_index), 0), len(slide_files) - 1
        )

        previous_col, position_col, next_col = st.columns([1, 2, 1])
        with previous_col:
            previous = st.button(
                "← Previous",
                disabled=st.session_state.slide_index == 0,
                key="slide_previous",
                width="stretch",
            )
        with position_col:
            position_placeholder = st.empty()
        with next_col:
            next_slide = st.button(
                "Next →",
                disabled=st.session_state.slide_index == len(slide_files) - 1,
                key="slide_next",
                type="primary",
                width="stretch",
            )
        if previous:
            st.session_state.slide_index -= 1
        if next_slide:
            st.session_state.slide_index += 1
        # Enforce the valid range after the click as well, so the UI can never
        # show a counter such as "Slide 5 of 4".
        st.session_state.slide_index = min(
            max(st.session_state.slide_index, 0), len(slide_files) - 1
        )
        position_placeholder.markdown(
            f"<div style='text-align:center;padding:.45rem;font-weight:700'>"
            f"Slide {st.session_state.slide_index + 1} of {len(slide_files)}</div>",
            unsafe_allow_html=True,
        )
        st.image(
            str(slide_files[st.session_state.slide_index]),
            caption="Presentation slide preview",
            width="stretch",
        )
    else:
        st.info(
            "To show slides here, add the generated preview images to "
            "`docs/slide_previews/`. The original presentation is available below."
        )

    st.divider()
    st.subheader("Project documents")
    st.caption("These files will be available to visitors of the deployed app.")
    documents = [
        ("Project proposal", "Research question, scope, and planned approach.", "CS671-AI-Phishing-Project-Proposal.pdf", "application/pdf"),
        ("Presentation slides", "The complete presentation deck.", "Golden_Nakhate_CS671_AI_Phishing_Presentation.pptx", "application/vnd.openxmlformats-officedocument.presentationml.presentation"),
        ("Talking points", "A concise guide for presenting the project.", "Golden_Nakhate_Talking_Points.pdf", "application/pdf"),
        ("Written report", "The project findings and discussion.", "Golden_Nakhate_Written_Report.pdf", "application/pdf"),
    ]
    for start in range(0, len(documents), 2):
        columns = st.columns(2)
        for column, (title, description, filename, mime_type) in zip(columns, documents[start:start + 2]):
            path = docs_folder / filename
            with column:
                with st.container(border=True):
                    st.markdown(f"#### {title}")
                    st.caption(description)
                    if path.is_file():
                        st.download_button(
                            f"Download {title}",
                            data=path.read_bytes(),
                            file_name=filename,
                            mime=mime_type,
                            key=f"download-{filename}",
                            width="stretch",
                        )
                    else:
                        st.warning(f"Add `{filename}` to the `docs/` folder to enable this download.")


# Configure the browser page and show a compact project heading.
st.set_page_config(
    page_title="AI, Phishing & Defense | Research Showcase",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
render_styles()
st.markdown(
    """
<div class="hero">
      <div class="eyebrow">Cybersecurity · AI/ML research demo</div>
      <h1>AI, phishing, and layered defense</h1>
      <p>Try the models first. Explore the project story and presentation when you’re ready.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.link_button(
    "View the project on GitHub",
    "https://github.com/bhushannakhate/phishing-project",
)

section = st.radio(
    "Choose a section",
    ["🧪 Try the models", "▶ Slides & documents", "ℹ️ Project overview"],
    horizontal=True,
    label_visibility="collapsed",
    key="main_section",
)
if section == "🧪 Try the models":
    show_model_demo()
elif section == "▶ Slides & documents":
    show_research_library()
else:
    show_project_tour()

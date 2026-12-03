# AI-Generated Phishing and Social Engineering

An educational cybersecurity research project exploring how generative AI may change email phishing and what layered defenses organizations can use to reduce risk.

> **Research demo:** The models are for learning and academic demonstration. Their predictions can be wrong and are not a substitute for an organization's email security controls. Use fictional or approved sample text in the app; never enter real credentials or sensitive emails.

## The project question

**How has generative AI changed phishing and social engineering attacks, and what layered defense strategies can organizations use to reduce their impact?**

The project focuses on email phishing and spear-phishing, with brief consideration of impersonation and related social engineering. We do not send phishing messages to real people or conduct unauthorized testing.

## What you can explore

- Learn the project workflow, cybersecurity context, and key AI/ML concepts in the Streamlit app.
- Try two model demonstrations built for different research questions.
- Browse the project presentation and download the proposal, written report, and talking points.
- Read the notebooks and feature extraction code used in the analysis.

## Two separate model flows

The models use different datasets and predict different labels. Keep their results separate.

```mermaid
flowchart TD
    email["Sample email"]
    email --> flow1["Dataset 1: subject + visible body"]
    flow1 --> model1["TF-IDF + logistic regression"]
    model1 --> result1["Legitimate or phishing"]
    email --> flow2["Dataset 2: body text"]
    flow2 --> features["17 stylometric features"]
    features --> model2["StandardScaler + logistic regression"]
    model2 --> result2["Human or LLM dataset label"]
```

### Dataset 1: phishing vs. legitimate

This text-classification model predicts whether an email resembles a legitimate message or a phishing example.

- Input: email subject plus visible body text.
- Text representation: TF-IDF word unigrams and bigrams.
- Classifier: logistic regression.
- Labels: `0` = legitimate; `1` = phishing.
- The application does not inspect sender authentication, attachments, or live links.

Dataset source: [Phishing Email Curated Datasets on Zenodo](https://zenodo.org/records/8339691). See [`data/README.md`](data/README.md) for provenance and handling notes.

### Dataset 2: human-written vs. LLM-generated phishing

All examples in this dataset are phishing. This model predicts the dataset's human or LLM authorship label; **it does not predict whether an email is phishing**.

- Input: message body transformed into 17 stylometric features.
- Classifier: standardized features followed by logistic regression.
- Label: `human` or `llm`, as documented by Dataset 2.
- The model's authorship result is meaningful only in the context of this dataset and its phishing examples.

Dataset source: [Cross-model phishing evaluation on Zenodo](https://zenodo.org/records/20250116). See [`data/README.md`](data/README.md) for the dataset audit and handling notes.

## Evaluation results

The values below are the mean results from the five-fold evaluation described in the project's notebooks. They summarize performance on these datasets and splits; they do not guarantee performance on new messages or in a real organization's inbox.

| Research task | Evaluation | Accuracy | Additional metrics |
|---|---|---:|---|
| Dataset 1: phishing vs. legitimate | 5-fold cross-validation | 98.9% | Phishing precision: 99.3%; phishing recall: 98.6%; phishing F1: 98.9% |
| Dataset 2: human vs. LLM phishing authorship | 5-fold stratified group cross-validation | 93.7% | Balanced accuracy: 93.7% |

**Metric guide:** Accuracy is the share of examples classified correctly. Phishing precision measures how often a phishing prediction was correct in the evaluation data. Phishing recall measures how many actual phishing examples the model caught in the evaluation data.

## Project workflow

1. **Define the research scope.** Focus on email phishing and social engineering; do not conduct unauthorized testing.
2. **Audit the datasets.** Check what each dataset's labels mean, how its examples were collected, and what limitations are documented.
3. **Prepare the model inputs.** Clean Dataset 1 email text; extract Dataset 2's 17 stylometric features.
4. **Train and evaluate separately.** Keep phishing labels separate from authorship labels and use held-out folds for evaluation.
5. **Review errors and limits.** Examine missed phishing examples and false alarms; avoid treating dataset scores as operational guarantees.
6. **Present a layered defense.** Combine email security, strong authentication, human reporting and awareness, and incident response.

## Repository guide

| Path | Purpose |
|---|---|
| `app.py` | Streamlit research demo and project guide |
| `models/phishing_email_classifier.joblib` | Saved Dataset 1 phishing classifier |
| `models/human_llm_classifier.joblib` | Saved Dataset 2 authorship classifier and feature names |
| `notebooks/dataset1_phishing_classification.ipynb` | Dataset 1 exploration, preprocessing, evaluation, and model creation |
| `notebooks/dataset2_audit.ipynb` | Dataset 2 audit, feature analysis, grouped evaluation, and authorship model work |
| `phishing_detector/05_extract_features.py` | Extracts the 17 stylometric features used by Dataset 2 |
| `data/README.md` | Dataset sources, labels, provenance, and handling decisions |
| `docs/` | Project proposal, presentation, talking points, and written report |

## Run the app locally

The repository uses `uv` to manage Python dependencies. `uv sync` installs the
spaCy English model used by the authorship demo.

```bash
uv sync
uv run streamlit run app.py
```

Open the local URL printed in the terminal. The app expects both saved model files under `models/`, the feature extractor under `phishing_detector/`, and project documents under `docs/`.

If the Dataset 2 feature extractor reports that its spaCy language model is missing, run `uv sync` again before running the authorship demo.

## Data and privacy

- Keep raw email datasets local unless their license, privacy, provenance, and redistribution permissions have been reviewed.
- Do not infer AI or human authorship from a phishing label.
- Do not combine the two datasets or transfer labels between them.
- Do not open or follow URLs found in email data.
- Do not commit API keys, credentials, or other secrets.

## Limitations

- Both datasets are curated samples and may not represent today's messages, every organization, or every attacker.
- Dataset 1's model uses subject and visible body text; it does not examine full email headers, sender authentication, attachments, or link destinations.
- Dataset 2 contains phishing examples in both authorship groups, so its classifier is not a general AI-text detector or phishing detector.
- High cross-validation scores do not establish performance on new data, in production, or across different organizations.
- Human review and layered organizational defenses remain important.

## Project materials

The app's **Slides & documents** tab previews the presentation and offers downloads for the proposal, presentation, talking points, and written report. The **Project overview** tab can display README files found in the repository.

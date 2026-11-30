# AI-Generated Phishing and Email Classification

This project studies email phishing, AI-assisted phishing, and layered defenses. It uses two independent datasets to answer two different classification questions.

The project is for defensive academic research. It does not send phishing messages or perform unauthorized testing.

## Research question

How has generative AI changed phishing and social engineering attacks, and what layered defense strategies can organizations use to reduce their impact?

## Two separate classification tasks

The labels from the two datasets are not combined or transferred between tasks.

| Dataset | Prediction task | What the model does not answer |
|---|---|---|
| Dataset 1: `Nazario_5.csv` | Legitimate email (`0`) or phishing email (`1`) | Whether a phishing email was written by a human or an AI |
| Dataset 2: `corpus_features.csv` | Human-written or LLM-generated, among phishing examples | Whether an email is phishing or legitimate |

## Dataset 1: phishing classification

**Source:** [Phishing Email Curated Datasets, Zenodo](https://zenodo.org/records/8339691)

The selected file, `Nazario_5.csv`, originally contained 3,065 rows: 1,500 legitimate and 1,565 phishing emails. Two rows explicitly identified themselves as mail-folder software artifacts, so they were excluded from the modeling copy without changing the original labels. The final modeling copy contains 3,063 rows: 1,500 legitimate and 1,563 phishing.

The model uses the email subject and body. HTML markup is converted to visible text. TF-IDF represents individual words and two-word phrases, and logistic regression predicts the label.

### Dataset 1 evaluation

Evaluation used stratified five-fold cross-validation.

- Average accuracy: **98.9%**
- Phishing precision: **99.3%**
- Phishing recall: **98.6%**
- Phishing F1 score: **98.9%**

Combined out-of-fold confusion matrix (rows are actual labels; columns are predictions; order is legitimate, phishing):

|  | Predicted legitimate | Predicted phishing |
|---|---:|---:|
| Actual legitimate | 1,489 | 11 |
| Actual phishing | 22 | 1,541 |

The saved model is `models/phishing_email_classifier.joblib`. It contains the fitted TF-IDF vectorizer and logistic regression classifier. New messages must be prepared with the same subject/body and HTML-to-visible-text preprocessing used during training. The separate `urls`, sender, receiver, and date columns are not model inputs.

## Dataset 2: human-written vs. LLM-generated phishing

**Source:** [Cross-model evaluation of phishing detectors against LLM-generated emails, Zenodo](https://zenodo.org/records/20250116)

The dataset contains 9,986 phishing examples: 5,000 labeled `human` and 4,986 labeled `llm`. The analysis used the provided stylometric features and `label_origin`. Email text, row ID, source, and category were excluded. Identical feature rows were kept together during grouped, stratified five-fold evaluation.

### Dataset 2 evaluation

- Average accuracy: **93.7%**
- Average balanced accuracy: **93.7%**

Combined out-of-fold confusion matrix (rows are actual labels; columns are predictions; order is human, LLM):

|  | Predicted human | Predicted LLM |
|---|---:|---:|
| Actual human | 4,588 | 412 |
| Actual LLM | 214 | 4,772 |

The saved model is `models/human_llm_classifier.joblib`. Its prediction concerns the human/LLM labels in this dataset; it is not a phishing detector.

## Interpretation and limitations

The models answer different questions and their accuracy scores should not be treated as a direct comparison. Both evaluations are within their respective curated datasets. They do not establish performance on new organizations, current email sources, or future messages.

The Dataset 1 result is our experiment, not a reproduction of the dataset authors’ reported benchmark. The authors’ paper describes experiments on other curated datasets and a different set of classifiers.

Dataset 2 contains phishing examples in both authorship groups. Its labels must not be used to infer authorship in Dataset 1. Neither model should be treated as proof that a specific email is safe, phishing, human-written, or AI-generated.

## Layered defense recommendations

Use classifiers as one signal within a broader defense. Combine email filtering and sender authentication, phishing-resistant multi-factor authentication, clear employee reporting procedures, and independent verification of unusual requests.

- [NIST: Phishing guidance](https://www.nist.gov/itl/smallbusinesscyber/guidance-topic/phishing)
- [CISA: Implementing phishing-resistant MFA](https://www.cisa.gov/resources-tools/resources/implementing-phishing-resistant-mfa)

## Project structure

```text
data/
  README.md
  external/                         # Local data; excluded from Git
notebooks/
  dataset1_phishing_classification.ipynb
  dataset2_audit.ipynb
models/
  phishing_email_classifier.joblib
  human_llm_classifier.joblib
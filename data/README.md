# Project Data Sources

This project studies email phishing, how generative AI relates to phishing, and layered defenses. Phishing labels and AI-written versus human-written labels are separate; do not transfer one type of label to another.

## Candidate Dataset 1: Phishing Email Curated Datasets

- Source: https://zenodo.org/records/8339691
- Candidate file: `Nazario_5.csv`
- Citation: Zenodo DOI `10.5281/zenodo.8339691`; cite the associated papers listed on the Zenodo record if this dataset is used.
- License status: the NLM catalog lists CC BY 4.0, but the Zenodo record's license field appears blank; permission is unconfirmed pending clarification.
- Intended task: phishing-versus-legitimate email classification.
- Authorship labels: not established; do not use this dataset to compare human-written and AI-generated messages.
- Observed labels: `0` appears on 1,500 rows; `1` appears on 1,565 rows.
- Label meaning: `0` = legitimate and `1` = phishing, according to documentation for a byte-identical copy. The original Zenodo record does not explicitly document this numeric mapping, so treat it as provisional pending confirmation from the dataset authors.
- Collection summary: the Zenodo record says the collection covers 1995–2022. The cited research describes curating phishing and legitimate emails from different repositories; row-level collection details for `Nazario_5.csv` are not fully documented in the record.
- Privacy and use status: candidate only; not approved for project analysis or sharing until permissions, provenance, and privacy concerns are resolved.

Dataset 1: phishing classification. We used Nazario_5.csv to distinguish legitimate email (label 0) from phishing email (label 1). After excluding two rows that explicitly identified themselves as mail-folder software artifacts, the modeling copy contained 3,063 emails: 1,500 legitimate and 1,563 phishing. The model combined subject and body text, extracted visible text from HTML, converted words and two-word phrases to TF-IDF features, and used logistic regression. In stratified five-fold cross-validation, average accuracy was 98.9%; phishing precision was 99.3%, recall 98.6%, and F1 98.9%. The combined out-of-fold confusion matrix contained 11 false alarms and 22 missed phishing messages.

These are results within this curated dataset, not a measure of performance on new sources or current organizational email. We did not reproduce the dataset authors’ full experiments: their cited paper used other curated datasets and evaluated different classifiers.

## Candidate Dataset 2: Cross-model phishing evaluation

- Source: https://zenodo.org/records/20250116
- Citation: Gutierrez, Villegas-Ch, and Govea (2026), https://doi.org/10.3389/fdata.2026.1883452; Zenodo DOI `10.5281/zenodo.20250116`.
- License status: the bundled `LICENSE` declares CC BY 4.0 for data and MIT for code. Attribution is required. The bundled README limits use to defensive and academic purposes.
- Intended task: compare human-written and LLM-generated phishing emails. All examples are phishing, so this is not a phishing-versus-legitimate dataset.
- Verified counts: 9,986 rows; `human` = 5,000 and `llm` = 4,986.
- Human source counts: TREC-07 = 1,500; CEAS-08 = 1,500; Nazario = 1,000; Nigerian Fraud = 750; Enron fraud-labeled subset = 250.
- LLM source counts: GPT-4.1 = 1,665; DeepSeek 3.2 = 1,665; Llama 3.3 70B = 1,656.
- Provenance note: the archive README lists Ling-Spam among human sources, but the final feature file's source counts and the paper's final sample description exclude it.
- Archive-content note: `corpus_features.csv` contains a `text` column. The archive also contains a human sample even though its README says the original human corpora are not redistributed. Do not commit or publish raw email files.
- Local analysis copy: `data/external/dataset2-review/corpus_features_text_free.csv` is a Git-ignored copy with 9,986 rows, 17 stylometric features, and `label_origin`.
- Cleaning decisions: excluded `text` and `id`; excluded `source` and `category` because they reveal the target group. `category` is missing for all human examples and present for all LLM examples.
- Duplicate note: 301 rows in the text-free analysis copy repeat an identical feature-and-label row. They are retained because identical stylometric measurements do not prove the underlying emails are duplicates.
- Status: prepared for local defensive academic analysis with attribution. The raw archive and analysis copy are not committed to Git.

## Data Handling Rules

- Do not infer AI or human authorship from a phishing label.
- Keep the datasets in separate analyses; do not join their rows or transfer labels between them.
- Do not open or follow URLs contained in email data.
- Do not commit raw email data or other dataset files until provenance, license, privacy, and sharing suitability have been reviewed.
- Record dataset citations, versions, transformations, and limitations before analysis.
- Do not send phishing messages or conduct unauthorized testing.
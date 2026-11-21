# Project Scope

## Project overview

This project has two connected parts:

1. **Research project:** Compare AI-assisted phishing with conventional phishing using published research and documented examples. Examine organizational risks and the technical and human-centered defenses that can reduce harm.
2. **Learning prototype:** Build a small, defensive demo that analyzes prepared email examples and explains possible warning signs. The prototype supports learning AI/ML engineering; it does not replace the research deliverable.

The course project will not send phishing messages to real people or conduct unauthorized testing.

## Research question

How has generative AI changed email phishing and related social engineering, and what layered defense strategies can organizations use to reduce the impact?

The main focus is email-based phishing and spear-phishing. Impersonation and related social engineering tactics may be discussed briefly.

## Research scope

The research will compare conventional and AI-assisted phishing across:

- Personalization
- Scalability
- Observable indicators
- Organizational risks
- Defensive coverage

The comparison will use credible academic research, government guidance, and documented cases. For each study or case, the project will record its setting, methods, evidence, and limitations. Findings from one study will not be assumed to apply to every organization.

The final research deliverables are a cited comparison matrix, a concise report, and a presentation. Recommendations will consider layered defenses, including email filtering, sender authentication such as SPF, DKIM, and DMARC, phishing-resistant multifactor authentication, awareness and reporting procedures, and incident response.

## Learning prototype scope

The prototype will demonstrate a defensive email-analysis workflow:

1. A user provides a prepared email example.
2. A traditional ML classifier estimates whether the example resembles phishing.
3. A retrieval step finds relevant passages from a curated set of defensive guidance.
4. An LLM explains the model result using the supplied signals and retrieved passages.
5. The app displays the explanation with its sources and limitations.

MCP may be added as a local, read-only way for an AI client to access the analysis and retrieval functions. It is a stretch integration after the basic classifier, retrieval, and explanation flow works.

## Prototype input

The first version will accept prepared email text, such as a subject and body, through a local demo or API.

The first version will not connect to a user's email account or read a live inbox. Only public, permitted examples or clearly identified synthetic examples will be used.

## Prototype labels and output

The classifier's main target labels will be:

- `phishing`
- `non-phishing`

The dataset may also record message origin separately:

- `human-written`
- `AI-assisted`
- `unknown`

Phishing status and writing origin are different facts. An email will be described as AI-assisted or conventional only when a reliable source documents how it was created. The project will not infer AI use from polished wording.

The prototype may return:

- A model-generated risk estimate
- A short list of text signals that influenced the estimate
- Relevant passages from defensive guidance
- An LLM-generated explanation tied to those passages
- Source information and a limitations note

The risk estimate is not proof that an email is malicious or safe. Any threshold used to show a warning will be documented and selected after model evaluation.

## Data sources and data handling

For the research, the initial source set will include the studies and guidance listed in the project proposal. Additional sources will be selected based on relevance, credibility, and whether their methods and limitations can be reviewed.

For the prototype, use a public, labeled dataset only after recording:

- Dataset name and source
- License or terms of use
- How examples were collected
- What each label means
- Whether writing origin is documented
- Known limitations and possible bias

If no suitable dataset is available for the intended use, use clearly identified synthetic examples for demonstrating the software workflow. Synthetic examples will not be treated as evidence about real-world phishing rates or detector performance.

Do not use private inbox messages or unnecessary personal information. Preserve source information needed to understand dataset provenance and research claims.

## Success criteria

### Research deliverable

The research portion is successful when it:

- Provides a cited comparison matrix covering personalization, scalability, indicators, risks, and defensive coverage.
- Summarizes credible studies and guidance without claiming that AI-assisted phishing always succeeds.
- Records the settings and limitations of the evidence.
- Recommends a layered defense that includes technical safeguards and human-centered practices.
- Produces the required report and presentation.

### Learning prototype

The prototype portion is successful when it:

- Accepts a prepared email example in the documented input format.
- Produces a repeatable phishing or non-phishing prediction and risk estimate.
- Is evaluated on examples kept separate from model training.
- Reports precision, recall, F1, and a confusion matrix, including false positives and false negatives.
- Retrieves relevant defensive guidance and displays source information.
- Uses the LLM to explain only the supplied model signals and retrieved evidence, and says when the evidence is insufficient.
- Clearly states that its output is advisory and may be wrong.

No numeric accuracy target is promised before the dataset and baseline have been examined. Results will be reported with their dataset and study limitations.

## Limitations

- Email wording alone cannot reliably determine whether a message is phishing.
- A classifier can miss phishing examples and can incorrectly flag legitimate messages.
- Results depend on the selected dataset, its labels, and how representative it is.
- AI-assisted versus conventional comparisons are possible only when the source documents message origin.
- An LLM can produce unsupported statements, so explanations must be checked against retrieved sources.
- A small educational prototype cannot represent every organization's email environment or security controls.

## Safety boundaries

The project will:

- Analyze only prepared, public, permitted, or clearly synthetic examples.
- Keep analysis local or within an explicitly configured development environment.
- Use the prototype as an advisory learning tool.

The project will not:

- Send phishing messages to real people.
- Collect private email or credentials.
- Test against people or systems without authorization.
- Automatically send, delete, quarantine, or block messages.
- Visit links contained in analyzed messages.
- Treat model output as a final security decision.

## Initial source set

The following references are starting points from the project proposal. Their claims, methods, publication details, and limitations will be checked before they are used in the final report.

- Cybersecurity and Infrastructure Security Agency. “Require Multifactor Authentication.” https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/requiremultifactor-authentication
- Eze, C. S., & Shamir, L. (2024). “Analysis and Prevention of AI-Based Phishing Email Attacks.” https://arxiv.org/abs/2405.05435
- Opara, C., Modesti, P., & Golightly, L. (2025). “Evaluating Spam Filters and Stylometric Detection of AI-Generated Phishing Emails.” *Expert Systems with Applications, 276*, Article 127044. https://www.sciencedirect.com/science/article/pii/S0957417425006669
- Weinz, M., Zannone, N., Allodi, L., & Apruzzese, G. (2025). “The Impact of Emerging Phishing Threats: Assessing Quishing and LLM-Generated Phishing Emails Against Organizations.” https://arxiv.org/abs/2505.12104
# JobKavach: Fraudulent Job and Internship Detector

**Hackathon:** AI BuildFest 2026 (Frontend Arena x Adaption)
**Track / Problem Statement:** Track 01, AI for Trust and Security, PS 01: Intelligent Detection of Fraudulent Job and Internship Opportunities
**Team:** Nexus Coders
**Members:** Anoop Mishra, [MEMBER 2 NAME]
**Point of contact:** Anoop Mishra, [EMAIL]

**Demo video:** [PASTE LINK]
**Live app (optional):** [PASTE LINK]
**Model weights (optional):** [HUGGING FACE LINK]

## 1. Problem
Students and job seekers are exposed to fake job postings and internship scams. These lead to money loss, identity theft and exploitation. JobKavach checks a job or internship posting before the person applies and says how risky it is and why.

## 2. Solution
The user pastes a job posting into the app. JobKavach returns:
1. A fraud-risk verdict and risk level, from a model we trained with Adaption AutoScientist.
2. A plain-language explanation of which patterns made the posting suspicious (for example upfront fees, unrealistic salary, personal-data requests, vague company details, messaging-app-only contact).
3. A simple interface where anyone can evaluate a posting.

## 3. Dataset (Adaption Adaptive Data)
- **Source:** Kaggle "Real / Fake Job Posting Prediction" (EMSCAD), `fake_job_postings.csv`: 17,880 postings, 866 labelled fraudulent. Credit to the original dataset authors.
- **Preparation:** `prepare_data.py` selects the useful fields (title, company profile, description, requirements, benefits, salary, etc.), builds training examples and splits them into `train.csv`, `train_500.csv` and `test.csv`. `seed_jobguard.csv` holds [DESCRIBE: seed examples].
- **Adaptive Data:** we uploaded `train_500.csv` to Adaption and ran Adaptive Data, which produced the augmented version `train_500.csv (augmented)` (status: Success). `train.csv` was also augmented.
- **Imbalance:** fraud postings are about 4.8% of the data. [DESCRIBE how you handled this, for example by balancing the 500-row sample.]

## 4. Model training (Adaption AutoScientist)
- We trained our own model with AutoScientist on the augmented `train_500.csv`.
- Run status: **Success**. Reported gain: **76.6%** over [BASE MODEL / METRIC NAME].
- Screenshots of the Adaption dashboard are in `screenshots/`.
- Training was done on Adaption, not by calling a third-party AI API.

## 5. Results
| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Baseline (`baseline.py`) | [..] | [..] | [..] | [..] |
| AutoScientist-trained model | [..] | [..] | [..] | [..] |

Evaluated on `test.csv`. [ADD 1 or 2 sentences about what the numbers show.]

## 6. How to run
```bash
git clone https://github.com/Anupmish1974/JobKavach_kit
cd JobKavach_kit
pip install -r requirements.txt   # add this file if missing
python prepare_data.py            # rebuilds the datasets
python baseline.py                # baseline score
python app.py                     # starts the app
```
[CHECK app.py: if it uses Streamlit, the command is `streamlit run app.py`. Mention any API key or env variable needed.]

## 7. Limitations
- The training data (EMSCAD) is mostly English and comes from an older period, so new scam styles may be missed.
- The model gives a risk estimate, not proof. Users should verify the company independently.
- Only 500 training rows were used for the AutoScientist run because of the 48-hour limit.
- [ADD your own limitations.]

## 8. Real-world usefulness
Students can check a posting in seconds before sharing documents or paying any fee. The explanation shows why a posting looks suspicious, so users learn to spot scams themselves.

## 9. Tools and AI disclosure
Adaption (Adaptive Data, AutoScientist), Python, [libraries]. Parts of the code and documentation were written with help from an AI assistant (Claude).

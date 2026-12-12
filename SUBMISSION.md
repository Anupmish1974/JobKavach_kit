# JobKavach: Fraudulent Job and Internship Detector

**Hackathon:** AI BuildFest 2026 (Frontend Arena x Adaption)
**Track / Problem Statement:** Track 01, AI for Trust and Security, PS 01: Intelligent Detection of Fraudulent Job and Internship Opportunities
**Team:** Nexus Coders
**Members:** Anoop Mishra, Neetu Singh
**Contact:** [mishraanoop204@gmail.om]9131952957
**Demo video:** [PASTE LINK]
**GitHub:** https://github.com/Anupmish1974/JobKavach_kit

## Honest status (please read first)
- Done and working: dataset preparation, Adaption Adaptive Data run, Adaption AutoScientist training run (status Success), and the full application code (`app.py`).
- Not finished: a live end-to-end demo of the trained model. We trained the model on Adaption, but we could not export the trained weights in time (the 8 GB weights download failed because of limited local disk space). In Colab we confirmed that the app code starts and loads the base model (Gemma 3 4B, 4-bit), but we did not run it with the trained weights. Because of this, we have **no accuracy numbers** for the trained model on `test.csv`. The only quantitative result we report is Adaption's own score (below).
- `app.py` is written to load the trained weights from `ADAPTER` once they are available (see "How to run").

## 1. Problem
Students and job seekers meet fake job postings and internship scams that cause money loss and identity theft. JobKavach is meant to check a posting before the person applies or pays anything.

## 2. Solution (design)
The user pastes a job or internship posting, or uploads a CSV (up to 50 rows). The app:
1. Asks the trained model for a JSON answer: risk (HIGH, MEDIUM or LOW), reasons and a next step.
2. Runs a simple keyword rule check (`FLAGS` in `prepare_data.py`) and shows the matching warning signals next to the model reasons.
3. Always shows the reminder: "This is a screening aid, not proof."

This covers the expected solution of PS 01: suspicious pattern analysis, risk assessment, understandable explanations, and an accessible interface (Gradio, with a single-posting tab and a batch CSV tab).

## 3. Dataset (Adaption Adaptive Data)
- **Source:** Kaggle "Real / Fake Job Posting Prediction" (`fake_job_postings.csv`): 17,880 postings, 866 labelled fraudulent. Credit to the original dataset authors.
- **Preparation:** `prepare_data.py` converts postings into prompt and completion pairs (the model is asked for risk, reasons and next step) and creates `train.csv`, `train_500.csv` and `test.csv`. `seed_jobguard.csv` contains [DESCRIBE: seed_jobguard.csv contains a selected sample of labelled postings from the Kaggle dataset, used as the seed for training data.,seed_jobguard.csv is the seed file used by prepare_data.py to build the training data.].
- **Adaptive Data run:** `train_500.csv` was uploaded to Adaption. The augmented result, `train_500.csv (augmented)`, has **20,001 rows** (average prompt 172 words, completion 487 words), English, domains Hr 44%, Career-workplace 42%, Legal 4%. `train.csv` was also augmented.
- Screenshots: `screenshots/`.

## 4. Model training (Adaption AutoScientist)
- Training model: `adaption_gemma_3_4b_pt_train_500_csv_eef9b900` (Gemma 3 4B, trained with AutoScientist SFT on the augmented dataset).
- Run status: **Success**. Training loss decreases over about 300 steps and validation loss is stable (see loss, learning-rate and gradient-norm charts in `screenshots/`).
- Adaption's reported score for this run: **base 23, adapted 77 (Gain 76.6%)**. This is Adaption's own evaluation score, not fraud-detection accuracy.

## 5. Evaluation
`python app.py --eval` scores a loaded model on `test.csv` and prints `scams_caught`, `false_alarms` and `exact_match`. We have not run it with the trained weights, so we do not report these numbers. `baseline.py` provides a baseline for comparison.

## 6. How to run
Google Colab with a T4 GPU:
```bash
git clone https://github.com/Anupmish1974/JobKavach_kit
cd JobKavach_kit
pip install -q gradio transformers peft bitsandbytes accelerate
export BASE=google/gemma-3-4b-pt          # needs the Gemma license accepted on Hugging Face
export ADAPTER=<hugging-face-repo-or-folder-with-the-trained-weights>
python app.py                              # opens the Gradio app
python app.py --eval                       # optional: score on test.csv
```

## 7. Limitations
- Live demo with the trained weights is not complete (see "Honest status").
- Only 500 original rows were used as the seed for the AutoScientist run.
- The source dataset (EMSCAD) is English and older, so new scam styles may be missed.
- The model gives a risk estimate, not proof. Users should verify the company independently.

## 8. Real-world usefulness
A student can check a posting in seconds before sharing documents or paying a registration fee, and the reasons help them learn the common scam patterns.

## 9. Tools and AI disclosure
Adaption (Adaptive Data, AutoScientist), Python, Gradio, Transformers, PEFT, bitsandbytes, Google Colab. Parts of the code and documentation were created with help from an AI assistant (Claude).

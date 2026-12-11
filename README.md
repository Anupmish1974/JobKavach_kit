# JobKavach: fraud checker for jobs and internships
AI BuildFest 2026, PS 01.

## Run
1. Download `fake_job_postings.csv` from Kaggle ("Real or Fake Job Posting Prediction", EMSCAD). Check its licence.
2. `python prepare_data.py` creates `train.csv` and `test.csv`.
3. Upload `train.csv` to Adaption, run Adaptive Data, then AutoScientist. Download the weights.
4. On Colab T4: see the top of `app.py`. Run with `--eval` first, then without it for the demo.

`python baseline.py` scores a simple TF-IDF baseline on the same test cases, for comparison.

## Data
EMSCAD sample (all fraud rows, 1500 real rows), 16 hand-written India-style examples, 32 rows from the JobGuard seed set, plus any rows generated in Adaption.

## Limitations
- EMSCAD is old (2012-2014) and mostly non-Indian.
- Training explanations come from keyword rules, so reasons can be generic or wrong in context.
- The test set is 12 hand-written cases: a smoke test, not a benchmark.
- Output is a screening aid, not proof of fraud.

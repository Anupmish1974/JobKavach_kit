# Unstop form answers ([ ] wali jagah apni real detail se bharo)

1. Team Name: [registered team name]

2. Project Title: JobKavach: AI Fraud Detector for Jobs and Internships

3. Problem Statement: PS 01, Intelligent Detection of Fraudulent Job & Internship Opportunities (Track 01: AI for Trust & Security). Students and job seekers face fake postings that ask for fees or personal data, leading to money loss and identity theft.

4. Project Description: A user pastes a job or internship posting. Our fine-tuned model returns a risk level (High, Medium, Low), plain-language reasons and a safe next step. A separate keyword check highlights signals such as fee requests, Telegram/WhatsApp hiring and requests for ID or bank data. It is built for students, freshers and placement cells.

5. Adaption Workflow: We prepared prompt-completion data from EMSCAD and India-style examples, [generated N rows with Invent-a-Dataset], processed it with Adaptive Data, and trained [base model] with AutoScientist. We then exported the weights and connected them to a Gradio app.

6. Dataset: EMSCAD (Kaggle "Real or Fake Job Posting Prediction"): all fraudulent rows and a random 1500 real rows, with long fields truncated and converted to prompt-completion pairs. Added 48 India-style seed examples [and N Adaption-generated rows]. Explanations were created with keyword rules. Final training rows: [number].

7. Source Code: [GitHub link]

8. Working Demo: [Gradio link]

9. Demo Video: [Drive/YouTube link]

10. Training Evidence: [Hugging Face link]. AutoScientist win rate: base [x] vs trained [y]. Our 12-case held-out smoke test: scams caught [a/6], false alarms [b/6]. TF-IDF baseline on the same cases: [paste baseline.py output]. Limitations: older, mostly non-Indian base data and a small test set.

---
# Invent-a-Dataset prompt
Create 500 examples of Indian job and internship postings, balanced across HIGH, MEDIUM and LOW fraud risk. Include registration-fee, task/rating, fake offer letter, OTP/ID theft and overseas visa scams, and also genuine postings, including ones that say "no fees". Use fictional company names. Columns: prompt, completion. prompt = "Check this job/internship posting for fraud. Reply only in JSON with keys risk (HIGH, MEDIUM or LOW), reasons (list), next_step.\n\nPOSTING:\n<posting>". completion = that JSON with specific reasons.

# Demo video (2 min)
0:00 Problem: fee maang ne wale fake offers
0:20 Scam posting paste karo, result dikhao
0:50 Genuine posting paste karo
1:10 Adaption: dataset, training run, win rate screenshots
1:40 Test result, limitations, aage ka plan

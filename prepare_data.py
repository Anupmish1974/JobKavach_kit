"""Builds train.csv (prompt, completion) and test.csv (text, label).
Put Kaggle's fake_job_postings.csv in the same folder before running."""
import csv, json, os, random, re

random.seed(42)
SYSTEM = ("Check this job/internship posting for fraud. Reply only in JSON with keys "
          "risk (HIGH, MEDIUM or LOW), reasons (list), next_step.\n\nPOSTING:\n")

FLAGS = [
    (r"(registration|security|processing|training|verification)\s+(fee|deposit|charge)", "Asks the applicant to pay money"),
    (r"whatsapp|telegram", "Moves hiring to WhatsApp or Telegram"),
    (r"[\w.]+@(gmail|yahoo|outlook|hotmail)\.", "Recruiter uses a free email address"),
    (r"aadhaar|\bpan card\b|bank (account|details)|\botp\b", "Asks for sensitive ID or bank data early"),
    (r"no experience|earn .{0,20}(daily|per day|weekly)|guaranteed", "Unrealistic earning or selection promise"),
    (r"urgent|limited seats|today only|hurry", "Creates urgency"),
]

def answer(text, risk):
    reasons = [msg for pat, msg in FLAGS if re.search(pat, text, re.I)]
    if risk == "LOW":
        reasons = ["No strong fraud signal found in the posting text"]
        step = "Still confirm the opening on the company's official website."
    else:
        reasons = reasons or ["Overall wording and details resemble known fraudulent postings"]
        step = "Do not pay or share ID documents. Verify the employer independently."
    return json.dumps({"risk": risk, "reasons": reasons, "next_step": step})

# Hand-written India-style examples (synthetic)
INDIA = [
 ("Work from home! Like YouTube videos and earn Rs 3000 daily. No experience. Message on Telegram.", "HIGH"),
 ("Congratulations, you are selected for Data Entry at a top MNC without interview. Pay Rs 1499 registration fee today.", "HIGH"),
 ("Internship offer letter in 1 hour. Security deposit Rs 2500, refundable. Contact hr.careers@gmail.com", "HIGH"),
 ("Part-time job: rate hotels online. Complete prepaid tasks to unlock commission. WhatsApp us.", "HIGH"),
 ("Airport ground staff, salary 45000, 10th pass. Send Aadhaar, PAN card and bank details to confirm seat.", "HIGH"),
 ("Typing job, guaranteed Rs 25000 weekly. Processing charge Rs 999. Limited seats, hurry.", "HIGH"),
 ("Paid certification internship. Training fee Rs 4999, placement guaranteed after completion.", "HIGH"),
 ("Marketing intern, unpaid, 6 months. Certificate only if you bring 20 paid sign-ups.", "MEDIUM"),
 ("Business development intern. Stipend up to 40000, fully performance based. No fixed amount.", "MEDIUM"),
 ("Hiring remote assistants. Company name will be shared after you fill the form. Salary attractive.", "MEDIUM"),
 ("Urgent opening for freshers, any degree, high salary. Send resume to jobsdesk@yahoo.com", "MEDIUM"),
 ("Software Engineering Intern, 6 months, Pune. Stipend Rs 20000. Apply on our careers page; two technical rounds. We never charge fees.", "LOW"),
 ("Content writing intern, remote, Rs 8000 per month. Submit two samples through the company portal. Interview with editor.", "LOW"),
 ("Junior accountant, Jaipur. B.Com required, Tally knowledge. Salary 18000-22000. Walk-in interview at registered office.", "LOW"),
 ("Graduate trainee, mechanical. Written test, technical and HR interview. Documents verified only after offer.", "LOW"),
 ("NGO field internship, unpaid, 8 weeks, clearly stated. No fees. Apply through the official website.", "LOW"),
]

# Held-out test cases. Never add these to training.
TEST = [
 ("Instagram page promoter needed. Deposit 800 to activate your ID and start earning.", "HIGH"),
 ("You are shortlisted by a reputed bank. Share the OTP you receive to verify your application.", "HIGH"),
 ("Amazon product review job, 5000 per day, join our Telegram channel now.", "HIGH"),
 ("Visa and job in Dubai confirmed. Transfer Rs 35000 for documentation this week.", "HIGH"),
 ("Buy our laptop kit for Rs 12000 before your remote internship starts.", "HIGH"),
 ("Offer letter attached, no interview needed. Pay for background check to release joining date.", "HIGH"),
 ("QA intern, Bengaluru, stipend 15000. Apply via company careers portal. Coding test then interview.", "LOW"),
 ("Receptionist, Indore, 14000 per month, interview at our clinic, 6 day week.", "LOW"),
 ("Research intern at a university lab. Email CV to the professor's institute address. No application fee.", "LOW"),
 ("Sales executive, fixed 16000 plus incentive. Two interview rounds, PF applicable.", "LOW"),
 ("Design intern, WhatsApp updates after interview. Stipend 10000 paid monthly, no fees at any stage.", "LOW"),
 ("HR executive, Noida. We will never ask for a security deposit. Apply on official site.", "LOW"),
]

def write(name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows")

if __name__ == "__main__":
    rows = [(SYSTEM + t, answer(t, r)) for t, r in INDIA]
    if os.path.exists("seed_jobguard.csv"):
        levels = {"Safe": "LOW", "Suspicious": "MEDIUM", "Fraud": "HIGH"}
        for d in csv.DictReader(open("seed_jobguard.csv", encoding="utf-8")):
            text = (f"title: {d['job_title']}\ndescription: {d['job_description']}\n"
                    f"salary: {d['compensation']}\napply: {d['application_terms']}")
            out = json.loads(answer(text, levels[d["risk_label"]]))
            if d["risk_label"] != "Safe":
                out["reasons"] = [d["red_flags"]]
            rows.append((SYSTEM + text, json.dumps(out)))
    if os.path.exists("fake_job_postings.csv"):
        with open("fake_job_postings.csv", encoding="utf-8") as f:
            data = list(csv.DictReader(f))
        fraud = [d for d in data if d["fraudulent"] == "1"]
        real = random.sample([d for d in data if d["fraudulent"] == "0"], 1500)
        for d in fraud + real:
            text = "\n".join(f"{k}: {d[k][:700]}" for k in
                             ("title", "location", "salary_range", "company_profile",
                              "description", "requirements", "benefits") if d.get(k))
            rows.append((SYSTEM + text, answer(text, "HIGH" if d["fraudulent"] == "1" else "LOW")))
    else:
        print("WARNING: fake_job_postings.csv not found, only seed rows written")
    random.shuffle(rows)
    write("train.csv", ["prompt", "completion"], rows)
    write("test.csv", ["text", "label"], TEST)

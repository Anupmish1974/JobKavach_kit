"""Run on Google Colab (T4 GPU).
  pip install -q gradio transformers peft bitsandbytes accelerate
  ADAPTER=<your HF repo or folder> BASE=<base model id> python app.py
  add --eval to score the model on test.csv"""
import csv, json, os, re, sys
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from prepare_data import SYSTEM, FLAGS

BASE, ADAPTER = os.environ["BASE"], os.environ["ADAPTER"]
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(
    BASE, device_map="auto",
    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16))
model = PeftModel.from_pretrained(model, ADAPTER).eval()

def ask(posting):
    ids = tok.apply_chat_template([{"role": "user", "content": SYSTEM + posting[:4000]}],
                                  add_generation_prompt=True, return_tensors="pt",
                                  return_dict=True).to(model.device)
    out = model.generate(**ids, max_new_tokens=250, do_sample=False)
    return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True)

def parse(raw):
    try:
        d = json.loads(re.search(r"\{.*\}", raw, re.S).group())
        if d.get("risk") in ("HIGH", "MEDIUM", "LOW"):
            return d
    except (AttributeError, ValueError):
        pass
    return {"risk": "UNCLEAR", "reasons": [raw.strip()], "next_step": "Verify manually."}

def check(posting):
    if not posting.strip():
        return "Paste a job or internship posting first."
    d = parse(ask(posting))
    hits = [m for p, m in FLAGS if re.search(p, posting, re.I)]
    text = f"## Risk: {d['risk']}\n\n**Model's reasons**\n"
    text += "".join(f"- {r}\n" for r in d.get("reasons", []))
    if hits:
        text += "\n**Keyword signals (rule check, read in context)**\n" + "".join(f"- {h}\n" for h in hits)
    return text + f"\n**Next step:** {d.get('next_step', '')}\n\n_This is a screening aid, not proof._"

def evaluate():
    rows = list(csv.DictReader(open("test.csv", encoding="utf-8")))
    preds = [parse(ask(r["text"]))["risk"] for r in rows]
    tp = sum(p in ("HIGH", "MEDIUM") and r["label"] == "HIGH" for p, r in zip(preds, rows))
    fp = sum(p in ("HIGH", "MEDIUM") and r["label"] == "LOW" for p, r in zip(preds, rows))
    n_pos = sum(r["label"] == "HIGH" for r in rows)
    print(f"cases={len(rows)} scams_caught={tp}/{n_pos} false_alarms={fp}/{len(rows)-n_pos} "
          f"exact_match={sum(p == r['label'] for p, r in zip(preds, rows))}/{len(rows)}")

if __name__ == "__main__":
    if "--eval" in sys.argv:
        evaluate()
    else:
        import gradio as gr

        def check_batch(path):
            rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
            if not rows or "job_description" not in rows[0]:
                raise gr.Error("CSV needs a job_description column.")
            out = []
            for r in rows[:50]:
                d = parse(ask("\n".join(f"{k}: {v}" for k, v in r.items() if k and v)))
                out.append([r.get("job_title", ""), d["risk"], "; ".join(map(str, d.get("reasons", [])))])
            return out

        with gr.Blocks(title="JobKavach") as ui:
            gr.Markdown("# JobKavach\nCheck a job or internship before you apply or pay.")
            with gr.Tab("Single posting"):
                box = gr.Textbox(lines=10, label="Paste the full posting, salary and how to apply")
                button = gr.Button("Check", variant="primary")
                result = gr.Markdown()
                gr.Examples([
                    ["Data entry intern. Rs 45000 for 1 hour daily. Pay Rs 499 registration fee on WhatsApp."],
                    ["Digital marketing intern. Up to Rs 25000, performance based. Send resume on WhatsApp."],
                    ["Data analyst intern, Rs 35000. Apply on careers portal. Two interviews, no fees."]], box)
                button.click(check, box, result)
            with gr.Tab("Batch CSV (max 50)"):
                upload = gr.File(file_types=[".csv"], type="filepath")
                table = gr.Dataframe(headers=["Title", "Risk", "Reasons"], wrap=True)
                upload.upload(check_batch, upload, table)
        ui.launch(share=True)

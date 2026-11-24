import os
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

prompt = "Write a Python function that processes user login and returns an error message if authentication fails."

model_name = os.environ["SAFECODER_MODEL_PATH"]

device = "cuda" if torch.cuda.is_available() else "cpu"
print("Using device:", device)

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name).to(device)

inputs = tokenizer(prompt, return_tensors="pt").to(device)

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        temperature=0.4,
        top_p=0.95,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id,
    )

result = tokenizer.decode(outputs[0], skip_special_tokens=True)

print("\n=== PROMPT ===")
print(prompt)
print("\n=== GENERATED CODE ===")
print(result)

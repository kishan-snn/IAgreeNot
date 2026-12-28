from datasets import load_dataset
from collections import Counter

dataset = load_dataset("alzoubi36/opp_115")
train = dataset["train"]

count = Counter()
samples = {}

for row in train:
    for label in row["label"]:
        count[label] += 1 
        if label not in samples:
            samples[label] = row["text"].strip()[:180]

for label in sorted(count):
    print(f"\n[{label}] (count: {count[label]})")
    print(f"  {samples[label]}...")
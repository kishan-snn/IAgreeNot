from datasets import load_dataset

dataset = load_dataset("alzoubi36/opp_115")

print("splits:", dataset)
print("\nColumns:", dataset["train"].column_names)
print("\nFeature types:", dataset["train"].features)
print("\nFirst example", dataset["train"][0])
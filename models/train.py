# Training stub using HuggingFace transformers.
# This script is a template; it uses the 'tweet_eval' dataset if available.
try:
    from datasets import load_dataset
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer
except Exception:
    print("Transformers/datasets not installed. This is a template.")
    exit(0)

MODEL = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL, num_labels=3)

dataset = load_dataset("tweet_eval", "sentiment")
def tokenize(batch):
    return tokenizer(batch["text"], truncation=True, padding="max_length", max_length=128)

tokenized = dataset.map(tokenize, batched=True)
tokenized = tokenized.remove_columns(["text"])
tokenized.set_format("torch")

training_args = TrainingArguments(output_dir="./models/out", evaluation_strategy="epoch", per_device_train_batch_size=16, num_train_epochs=1)
trainer = Trainer(model=model, args=training_args, train_dataset=tokenized["train"], eval_dataset=tokenized["validation"])
trainer.train()
trainer.save_model("./models/final")

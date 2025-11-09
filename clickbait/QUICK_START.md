# Quick Start Guide

Get your clickbait detection API up and running in minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Download Base Model

```bash
python setup_models.py
```

This downloads DistilBERT to `models/base_model/`.

## Step 3: Train LoRA Adapter

### Option A: Quick Test (Sample Data)

```bash
# Create sample dataset
python prepare_data.py --create_sample

# Train with sample data
python train_lora.py --train_file data/train.csv --val_file data/val.csv
```

### Option B: Use Your Own Dataset

1. Prepare your dataset in CSV format with columns: `title`, `content`, `label`
   - `label`: 0 for clean, 1 for clickbait

2. Split into train/val/test:
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv('your_dataset.csv')
train, temp = train_test_split(df, test_size=0.3, stratify=df['label'])
val, test = train_test_split(temp, test_size=0.5, stratify=temp['label'])
train.to_csv('data/train.csv', index=False)
val.to_csv('data/val.csv', index=False)
test.to_csv('data/test.csv', index=False)
```

3. Train:
```bash
python train_lora.py --train_file data/train.csv --val_file data/val.csv
```

## Step 4: Run the API

```bash
python run.py
```

Or:

```bash
uvicorn app.main:app --reload
```

## Step 5: Test the API

1. Open your browser: http://localhost:8000/docs
2. Click on `/analyze` endpoint
3. Click "Try it out"
4. Enter a test article:
```json
{
  "title": "You Won't Believe What Happened Next!",
  "content": "This is a clickbait article..."
}
```
5. Click "Execute"

## Expected Response

```json
{
  "score": 0.85,
  "label": "clickbait",
  "explanation": "The title uses emotional or sensational wording like 'you won't believe', which are common clickbait patterns."
}
```

## Troubleshooting

### "Base model not found"
- Run `python setup_models.py` to download the base model

### "LoRA adapter not found"
- Train the adapter using `python train_lora.py`
- Or place pre-trained adapter files in `models/lora_adapter/`

### Out of memory during training
- Reduce `--batch_size` (e.g., `--batch_size 8`)
- Reduce `MAX_LEN` in `train_lora.py`

### Poor model performance
- Use a larger, balanced dataset
- Train for more epochs: `--epochs 5`
- Adjust learning rate: `--learning_rate 1e-4`

## Next Steps

- Read [TRAINING_GUIDE.md](TRAINING_GUIDE.md) for advanced training options
- Read [MODELS_SETUP.md](MODELS_SETUP.md) for model setup details
- Customize the explanation engine in `app/explainer.py`


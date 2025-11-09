# LoRA Adapter Training Guide

This guide explains how to train a LoRA adapter for clickbait detection.

## Prerequisites

1. **Base Model**: The base model should be in `models/base_model/` (already set up)
2. **Dataset**: A dataset with clickbait and non-clickbait articles
3. **Dependencies**: Install training dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Dataset Format

Your dataset should be in CSV format with the following columns:

- `title`: Article title (string)
- `content`: Article content (string)
- `label`: Binary label (0 for clean, 1 for clickbait)

**Example:**
```csv
title,content,label
"You Won't Believe What Happened!", "Article content...", 1
"Local News: City Council Meeting", "Meeting details...", 0
```

## Quick Start

### Step 1: Prepare Your Dataset

**Option A: Create a sample dataset (for testing)**
```bash
python prepare_data.py --create_sample
```
This creates sample data in `data/` directory.

**Option B: Format your existing dataset**
```bash
python prepare_data.py --format your_dataset.csv --output data/train.csv
```

**Option C: Use your own CSV files**
Ensure your CSV has `title`, `content`, and `label` columns.

### Step 2: Split Your Dataset

Split your data into train/validation/test sets:
```bash
# Using prepare_data.py or manually
python -c "
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv('your_dataset.csv')
train, temp = train_test_split(df, test_size=0.3, stratify=df['label'])
val, test = train_test_split(temp, test_size=0.5, stratify=temp['label'])
train.to_csv('data/train.csv', index=False)
val.to_csv('data/val.csv', index=False)
test.to_csv('data/test.csv', index=False)
"
```

### Step 3: Train the LoRA Adapter

**Basic training:**
```bash
python train_lora.py --train_file data/train.csv --val_file data/val.csv
```

**With custom parameters:**
```bash
python train_lora.py \
    --train_file data/train.csv \
    --val_file data/val.csv \
    --test_file data/test.csv \
    --epochs 5 \
    --batch_size 32 \
    --learning_rate 2e-4 \
    --output_dir models/lora_adapter
```

### Step 4: Verify Training

After training, check that the adapter files were created:
```bash
ls models/lora_adapter/
# Should contain:
# - adapter_config.json
# - adapter_model.bin (or adapter_model.safetensors)
# - training_info.json
```

## Training Parameters

### LoRA Configuration (in `train_lora.py`)

- `r`: LoRA rank (default: 16)
  - Lower values (8): Fewer parameters, faster training, may underfit
  - Higher values (32, 64): More parameters, slower training, may overfit
  
- `lora_alpha`: LoRA alpha (default: 32)
  - Typically set to 2x the rank value
  
- `lora_dropout`: Dropout rate (default: 0.1)
  - Helps prevent overfitting

- `target_modules`: Which layers to apply LoRA to
  - For DistilBERT: `["q_lin", "k_lin", "v_lin", "out_lin"]`
  - For RoBERTa: `["query", "key", "value", "dense"]`

### Training Arguments

- `--epochs`: Number of training epochs (default: 3)
- `--batch_size`: Batch size (default: 16)
  - Increase if you have more GPU memory
  - Decrease if you run out of memory
- `--learning_rate`: Learning rate (default: 2e-4)
  - Typical range: 1e-4 to 5e-4

## Using Public Datasets

### Option 1: Clickbait Challenge Dataset

You can use the Clickbait Challenge dataset or similar:

```python
# Example: Load from HuggingFace (if available)
from datasets import load_dataset

dataset = load_dataset("clickbait_dataset_name")
# Process and save to CSV
```

### Option 2: Web Scraping

Create your own dataset by scraping news articles and labeling them.

### Option 3: Manual Labeling

Use tools like Label Studio to manually label articles.

## Monitoring Training

Training logs are saved to `./logs/`. You can monitor training using:

```bash
tensorboard --logdir ./logs
```

Or check the console output for metrics like:
- `accuracy`: Classification accuracy
- `precision`: Precision score
- `recall`: Recall score
- `f1`: F1 score
- `auc`: AUC-ROC score

## Tips for Better Performance

1. **More Data**: Collect a larger, balanced dataset
2. **Data Quality**: Ensure labels are accurate and consistent
3. **Hyperparameter Tuning**: Experiment with different learning rates, batch sizes, and LoRA ranks
4. **Early Stopping**: Monitor validation loss and stop if it starts increasing
5. **Class Balance**: Ensure roughly equal numbers of clickbait and clean examples

## Troubleshooting

### Out of Memory Error
- Reduce `batch_size`
- Reduce `max_length` in `train_lora.py`
- Use gradient accumulation

### Poor Performance
- Check data quality and labels
- Increase dataset size
- Try different hyperparameters
- Increase LoRA rank (r parameter)

### Training Too Slow
- Increase batch size (if memory allows)
- Use GPU if available
- Reduce number of epochs for testing

## Example Training Session

```bash
# 1. Prepare data
python prepare_data.py --create_sample

# 2. Train adapter
python train_lora.py \
    --train_file data/train.csv \
    --val_file data/val.csv \
    --epochs 5 \
    --batch_size 16

# 3. Test the API
python run.py
# Then test at http://localhost:8000/docs
```

## Next Steps

After training:
1. Verify the adapter works with the API
2. Test on unseen data
3. Fine-tune hyperparameters if needed
4. Deploy the model

## Resources

- [PEFT Documentation](https://huggingface.co/docs/peft)
- [Transformers Training Guide](https://huggingface.co/docs/transformers/training)
- [LoRA Paper](https://arxiv.org/abs/2106.09685)


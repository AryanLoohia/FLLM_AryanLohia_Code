# Training with Your Dataset

## Quick Start with `clickbait_mverdhei.csv`

Your dataset (`clickbait_mverdhei.csv`) has titles and labels but no content. The training script has been updated to handle this automatically.

### Option 1: Single Command (Auto-split)

Train with automatic train/val/test split:

```bash
python train_lora.py --dataset_file clickbait_mverdhei.csv --epochs 5 --batch_size 16
```

This will:
- Load your dataset
- Automatically split into train (80%), val (10%), test (10%)
- Train the LoRA adapter
- Save to `models/lora_adapter/`

### Option 2: Custom Split Ratio

```bash
python train_lora.py --dataset_file clickbait_mverdhei.csv --split_ratio 0.15 --epochs 5
```

This uses 15% for validation and 15% for test (70% train).

### Option 3: Pre-split Datasets

If you've already split your dataset:

```bash
python train_lora.py --train_file data/train.csv --val_file data/val.csv --test_file data/test.csv
```

## Full Training Command with All Options

```bash
python train_lora.py \
    --dataset_file clickbait_mverdhei.csv \
    --epochs 5 \
    --batch_size 32 \
    --learning_rate 2e-4 \
    --split_ratio 0.2 \
    --output_dir models/lora_adapter
```

## Training Parameters

- `--epochs`: Number of training epochs (default: 3, recommend: 5-10 for your dataset)
- `--batch_size`: Batch size (default: 16, increase if you have GPU memory)
- `--learning_rate`: Learning rate (default: 2e-4)
- `--split_ratio`: Validation/test split ratio (default: 0.2 = 20% val, 20% test)

## Dataset Format

Your dataset should have:
- `title`: Article title (required)
- `content`: Article content (optional - will use title only if missing)
- `label`: 0 for clean, 1 for clickbait (required)

## What Happens During Training

1. **Data Loading**: Loads your CSV file
2. **Data Cleaning**: Removes invalid rows, standardizes labels
3. **Auto-splitting**: Splits into train/val/test sets (stratified)
4. **Preprocessing**: Tokenizes titles (and content if available)
5. **Training**: Trains LoRA adapter on the base model
6. **Evaluation**: Evaluates on validation set
7. **Saving**: Saves adapter to `models/lora_adapter/`

## Monitoring Training

Training progress is logged to:
- Console output (metrics every 10 steps)
- `./logs/` directory (TensorBoard logs)

View with TensorBoard:
```bash
tensorboard --logdir ./logs
```

## Expected Output

```
Loading dataset from clickbait_mverdhei.csv
Loaded 32000 samples
Cleaned dataset: 32000 samples
Clickbait ratio: 50.00%
Split dataset:
  Train: 25600 samples (50.00% clickbait)
  Val: 3200 samples (50.00% clickbait)
  Test: 3200 samples (50.00% clickbait)

Training samples: 25600
Validation samples: 3200

Starting training...
...
✓ Training complete!
✓ Adapter saved to models/lora_adapter/
```

## Tips for Best Results

1. **More Epochs**: With 32K samples, try 5-10 epochs
2. **Batch Size**: Increase to 32 or 64 if you have GPU memory
3. **Learning Rate**: Try 1e-4 to 5e-4
4. **Monitor Validation**: Watch for overfitting (validation loss increasing)

## After Training

Once training completes, test your model:

```bash
python run.py
```

Then test at http://localhost:8000/docs

## Troubleshooting

### Out of Memory
- Reduce `--batch_size` to 8 or 16
- Reduce `MAX_LEN` in `train_lora.py` (line 21)

### Poor Performance
- Train for more epochs: `--epochs 10`
- Adjust learning rate: `--learning_rate 1e-4`
- Check data quality and balance

### Dataset Errors
- Ensure CSV has `title` and `label` columns
- Check for encoding issues (should be UTF-8)
- Verify labels are 0 or 1


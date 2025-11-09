@echo off
REM Quick training script for Windows

echo === LoRA Adapter Training ===
echo.

REM Check if data directory exists
if not exist "data" (
    echo Creating sample dataset...
    python prepare_data.py --create_sample
)

REM Train the adapter
echo Starting training...
python train_lora.py --train_file data/train.csv --val_file data/val.csv --epochs 3 --batch_size 16 --learning_rate 2e-4

echo.
echo === Training Complete ===
echo Adapter saved to: models/lora_adapter/


# Model Setup Guide

## Current Status

The model directories are currently **empty**:
- `models/base_model/` - ❌ Empty (needs base transformer model)
- `models/lora_adapter/` - ❌ Empty (needs trained LoRA adapter)

## Quick Setup

### Step 1: Download Base Model

Run the setup script:
```bash
python setup_models.py
```

This will download `distilbert-base-uncased` to `models/base_model/`.

**Alternative:** To use RoBERTa instead, edit `setup_models.py` and change:
```python
BASE_MODEL_NAME = "roberta-base"
```

### Step 2: Get LoRA Adapter

You need to either:

1. **Use a pre-trained adapter** (if you have one):
   - Copy `adapter_config.json` and `adapter_model.bin` to `models/lora_adapter/`

2. **Train your own adapter**:
   - Train a LoRA adapter using PEFT on a clickbait detection dataset
   - Save the adapter using:
     ```python
     from peft import PeftModel
     model.save_pretrained("models/lora_adapter")
     ```

## Expected Directory Structure

After setup, your directories should look like:

```
models/
├── base_model/
│   ├── config.json
│   ├── pytorch_model.bin (or model.safetensors)
│   ├── tokenizer_config.json
│   ├── tokenizer.json
│   ├── vocab.txt
│   └── ... (other model files)
│
└── lora_adapter/
    ├── adapter_config.json
    └── adapter_model.bin (or adapter_model.safetensors)
```

## Troubleshooting

### Base Model Not Found
- Make sure `models/base_model/` contains model files
- Run `python setup_models.py` to download the base model
- Check that you have internet connection for downloading

### LoRA Adapter Not Found
- Make sure `models/lora_adapter/` contains adapter files
- Verify `adapter_config.json` exists
- Verify `adapter_model.bin` or `adapter_model.safetensors` exists

### Model Loading Errors
- Check that model files are complete and not corrupted
- Ensure the base model and LoRA adapter are compatible
- Verify PyTorch and transformers libraries are installed correctly


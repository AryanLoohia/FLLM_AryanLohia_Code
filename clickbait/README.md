# Clickbait Detection API

A FastAPI backend service for detecting clickbait and sensationalism in news articles using a frozen HuggingFace encoder model (DistilBERT or RoBERTa) with a LoRA adapter.

## Features

- **Clickbait Detection**: Analyzes article titles and content to detect clickbait patterns
- **Probability Score**: Returns a score from 0 to 1 indicating clickbait probability
- **Classification Label**: Returns "clickbait" or "clean" label
- **Explanation**: Provides rule-based explanations for predictions (no LLM required)

## Architecture

- **Base Model**: Frozen HuggingFace encoder (DistilBERT or RoBERTa) stored in `models/base_model/`
- **LoRA Adapter**: Fine-tuned adapter for clickbait detection stored in `models/lora_adapter/`
- **Explanation Engine**: Rule-based system that analyzes title patterns and generates explanations

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Download Base Model

You have two options:

**Option A: Use the setup script (Recommended)**
```bash
python setup_models.py
```

This will automatically download DistilBERT base model to `models/base_model/`.

**Option B: Manual download**
- Download a base model (e.g., `distilbert-base-uncased` or `roberta-base`) from HuggingFace
- Save it to `models/base_model/` directory
- Required files: `config.json`, `pytorch_model.bin` (or `model.safetensors`), `tokenizer.json`, `vocab.txt`, etc.

### 3. Setup LoRA Adapter

The LoRA adapter needs to be trained separately or obtained from your training process. 

**Option A: Train your own adapter (Recommended)**

See [TRAINING_GUIDE.md](TRAINING_GUIDE.md) for detailed instructions. 

**Quick start with your dataset:**

If you have `clickbait_mverdhei.csv` or similar dataset:

```bash
# Simple one-command training (auto-splits dataset)
python train_lora.py --dataset_file clickbait_mverdhei.csv --epochs 5

# Or use the convenience script
python train_with_dataset.py
```

**With pre-split datasets:**

```bash
# 1. Prepare your dataset (or create a sample)
python prepare_data.py --create_sample

# 2. Train the LoRA adapter
python train_lora.py --train_file data/train.csv --val_file data/val.csv
```

**Option B: Use a pre-trained adapter**

If you have a pre-trained LoRA adapter, place the files in `models/lora_adapter/`:
- `adapter_config.json`
- `adapter_model.bin` (or `adapter_model.safetensors`)

### 4. Run the Service

**Quick Start:**
```bash
python run.py
```

**Alternative methods:**
```bash
# Using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Windows
start_api.bat

# Linux/Mac
./start_api.sh
```

The API will be available at:
- **Main API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

**📖 For detailed instructions, see [HOW_TO_RUN.md](HOW_TO_RUN.md)**

## API Endpoints

### Health Check

```bash
GET /health
```

Returns service health status.

### Analyze Article

```bash
POST /analyze
```

**Request Body:**
```json
{
  "title": "You Won't Believe What Happened Next!",
  "content": "This is the article content..."
}
```

**Response:**
```json
{
  "score": 0.85,
  "label": "clickbait",
  "explanation": "The title uses emotional or sensational wording like 'you won't believe', which are common clickbait patterns."
}
```

### API Documentation

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage Example

```python
import requests

url = "http://localhost:8000/analyze"
data = {
    "title": "This One Trick Will Change Your Life Forever!",
    "content": "Here's the article content..."
}

response = requests.post(url, json=data)
result = response.json()

print(f"Score: {result['score']}")
print(f"Label: {result['label']}")
print(f"Explanation: {result['explanation']}")
```

## Project Structure

```
clickbait/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application
│   ├── config.py         # Configuration settings
│   ├── model_loader.py   # Model loading and inference
│   ├── pipeline.py       # Detection pipeline
│   ├── explainer.py      # Rule-based explanation engine
│   └── schemas.py        # Pydantic models
├── models/
│   ├── base_model/       # Base transformer model
│   └── lora_adapter/     # LoRA adapter weights
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Configuration

Edit `app/config.py` to adjust:
- `BASE_MODEL_PATH`: Path to base model directory
- `LORA_ADAPTER_PATH`: Path to LoRA adapter directory
- `MAX_LEN`: Maximum sequence length for tokenization (default: 256)

## Notes

- The service automatically uses GPU if available, otherwise falls back to CPU
- The explanation engine uses rule-based patterns (no LLM required)
- Model files should be compatible with HuggingFace transformers and PEFT libraries


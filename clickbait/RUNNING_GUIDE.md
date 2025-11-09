# Complete Running Guide

## 🚀 Quick Start (3 Steps)

### Step 1: Verify Setup
Make sure you have:
- ✅ Base model in `models/base_model/`
- ✅ LoRA adapter in `models/lora_adapter/`
- ✅ Dependencies installed: `pip install -r requirements.txt`

### Step 2: Start the Server
```bash
python run.py
```

### Step 3: Test the API
Open your browser: http://localhost:8000/docs

---

## 📋 Detailed Steps

### 1. Check Prerequisites

**Verify model files exist:**
```bash
# Check base model
ls models/base_model/

# Check LoRA adapter
ls models/lora_adapter/
```

**Expected files:**
- `models/base_model/`: config.json, model.safetensors, tokenizer files
- `models/lora_adapter/`: adapter_config.json, adapter_model.safetensors

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the API

**Method 1: Python script (Recommended)**
```bash
python run.py
```

**Method 2: Uvicorn directly**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Method 3: Platform-specific scripts**
- Windows: `start_api.bat`
- Linux/Mac: `./start_api.sh`

### 4. Verify Server is Running

You should see output like:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Pipeline initialized successfully
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 5. Test the API

**Option A: Interactive Documentation (Easiest)**
1. Open http://localhost:8000/docs
2. Click on `/analyze` endpoint
3. Click "Try it out"
4. Enter test data:
   ```json
   {
     "title": "You Won't Believe What Happened Next!",
     "content": ""
   }
   ```
5. Click "Execute"
6. View results

**Option B: Using the test script**
```bash
python test_api.py
```

**Option C: Using cURL**
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"title": "Test title", "content": ""}'
```

**Option D: Using Python**
```python
import requests

response = requests.post(
    "http://localhost:8000/analyze",
    json={
        "title": "You Won't Believe What Happened Next!",
        "content": ""
    }
)
print(response.json())
```

---

## 🔍 Understanding the Response

### Example Response
```json
{
  "score": 0.9234,
  "label": "clickbait",
  "explanation": "The title uses emotional or sensational wording like 'you won't believe', which are common clickbait patterns."
}
```

### Response Fields
- **score**: Probability of clickbait (0.0 to 1.0)
  - Close to 1.0 = More likely clickbait
  - Close to 0.0 = More likely clean
- **label**: Classification result
  - "clickbait" if score > 0.5
  - "clean" if score <= 0.5
- **explanation**: Rule-based explanation of why it's classified as clickbait or clean

---

## 🧪 Test Cases

### Clickbait Examples
```json
{"title": "You Won't Believe What Happened Next!", "content": ""}
{"title": "This One Trick Will Change Your Life!", "content": ""}
{"title": "SHOCKING: The Truth They Don't Want You to Know!", "content": ""}
```

### Clean Examples
```json
{"title": "Scientists Discover New Breakthrough in Medicine", "content": ""}
{"title": "Local News: City Council Meeting Scheduled", "content": ""}
{"title": "Breaking: Major Policy Announcement Today", "content": ""}
```

---

## ⚙️ Configuration

### Change Port
Edit `run.py`:
```python
uvicorn.run(
    "app.main:app",
    host="0.0.0.0",
    port=8001,  # Change port here
    reload=True
)
```

### Change Model Paths
Edit `app/config.py`:
```python
BASE_MODEL_PATH = "models/base_model"
LORA_ADAPTER_PATH = "models/lora_adapter"
MAX_LEN = 256
```

---

## 🐛 Troubleshooting

### Problem: "Pipeline not initialized"

**Solution:**
1. Check model files exist
2. Check console logs for specific errors
3. Verify file permissions
4. Ensure models are compatible

### Problem: Port already in use

**Solution:**
```bash
# Use a different port
uvicorn app.main:app --port 8001
```

### Problem: Slow inference

**Possible causes:**
- Running on CPU (expected to be slower)
- Large batch size
- Long text inputs

**Solutions:**
- Use GPU if available (automatic)
- Reduce input length
- Check system resources

### Problem: Out of memory

**Solutions:**
- Reduce batch size
- Use CPU instead of GPU
- Reduce MAX_LEN in config

---

## 📊 Monitoring

### Check API Status
```bash
curl http://localhost:8000/health
```

### View Logs
Logs are printed to console. For production, redirect to file:
```bash
python run.py > api.log 2>&1
```

### Monitor Performance
Use the `/docs` endpoint to test and monitor response times.

---

## 🚀 Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Using Docker
```bash
docker build -t clickbait-api .
docker run -p 8000:8000 clickbait-api
```

### Using Systemd (Linux)
See [HOW_TO_RUN.md](HOW_TO_RUN.md) for systemd service configuration.

---

## 📚 Additional Resources

- [HOW_TO_RUN.md](HOW_TO_RUN.md) - Complete running guide
- [TRAINING_GUIDE.md](TRAINING_GUIDE.md) - Training instructions
- [TRAIN_WITH_DATASET.md](TRAIN_WITH_DATASET.md) - Dataset training guide
- [QUICK_START.md](QUICK_START.md) - Quick start guide

---

## ✅ Quick Checklist

- [ ] Dependencies installed
- [ ] Base model present
- [ ] LoRA adapter present
- [ ] Server started
- [ ] API accessible at http://localhost:8000
- [ ] Health check passes
- [ ] Test request works

---

## 🆘 Need Help?

1. Check the troubleshooting section
2. Review console logs for errors
3. Verify all model files are present
4. Check [HOW_TO_RUN.md](HOW_TO_RUN.md) for detailed help



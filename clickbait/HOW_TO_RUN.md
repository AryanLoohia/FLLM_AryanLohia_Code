# How to Run the Clickbait Detection API

Complete guide to running your clickbait detection service.

## Prerequisites Checklist

✅ **Base Model**: `models/base_model/` (should contain model files)
✅ **LoRA Adapter**: `models/lora_adapter/` (should contain adapter files)
✅ **Dependencies**: All packages installed from `requirements.txt`

## Quick Start

### 1. Install Dependencies (if not already installed)

```bash
pip install -r requirements.txt
```

### 2. Start the API Server

**Option A: Using the run script (Recommended)**
```bash
python run.py
```

**Option B: Using uvicorn directly**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Option C: Production mode (no auto-reload)**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. Verify the API is Running

Open your browser and visit:
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Root Endpoint**: http://localhost:8000/

You should see:
- Swagger UI at `/docs` (interactive API documentation)
- Health status at `/health`

## Using the API

### Method 1: Interactive API Documentation (Swagger UI)

1. Open http://localhost:8000/docs in your browser
2. Click on `/analyze` endpoint
3. Click "Try it out"
4. Enter your test data:
   ```json
   {
     "title": "You Won't Believe What Happened Next!",
     "content": ""
   }
   ```
5. Click "Execute"
6. View the response

### Method 2: Using cURL

```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "You Won'\''t Believe What Happened Next!",
       "content": ""
     }'
```

### Method 3: Using Python

```python
import requests

url = "http://localhost:8000/analyze"
data = {
    "title": "You Won't Believe What Happened Next!",
    "content": ""  # Optional - can be empty
}

response = requests.post(url, json=data)
result = response.json()

print(f"Score: {result['score']}")
print(f"Label: {result['label']}")
print(f"Explanation: {result['explanation']}")
```

### Method 4: Using JavaScript/Node.js

```javascript
const response = await fetch('http://localhost:8000/analyze', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    title: "You Won't Believe What Happened Next!",
    content: ""
  })
});

const result = await response.json();
console.log(result);
```

## API Endpoints

### 1. Health Check
```
GET /health
```

**Response:**
```json
{
  "status": "healthy"
}
```

### 2. Analyze Article
```
POST /analyze
```

**Request Body:**
```json
{
  "title": "Article title here",
  "content": "Article content (optional)"
}
```

**Response:**
```json
{
  "score": 0.85,
  "label": "clickbait",
  "explanation": "The title uses emotional or sensational wording..."
}
```

**Response Fields:**
- `score`: Clickbait probability (0.0 to 1.0)
- `label`: "clickbait" or "clean"
- `explanation`: Rule-based explanation of the prediction

## Expected Response Examples

### Clickbait Example

**Request:**
```json
{
  "title": "You Won't Believe What Happened Next!",
  "content": ""
}
```

**Response:**
```json
{
  "score": 0.9234,
  "label": "clickbait",
  "explanation": "The title uses emotional or sensational wording like 'you won't believe', which are common clickbait patterns."
}
```

### Clean Example

**Request:**
```json
{
  "title": "Scientists Discover New Breakthrough in Medicine",
  "content": "Researchers at MIT have announced a new medical breakthrough..."
}
```

**Response:**
```json
{
  "score": 0.1234,
  "label": "clean",
  "explanation": "The title does not contain strong emotional or manipulative indicators typical of clickbait."
}
```

## Troubleshooting

### Issue: "Pipeline not initialized"

**Problem**: Models not loaded properly

**Solutions:**
1. Check that `models/base_model/` contains model files
2. Check that `models/lora_adapter/` contains adapter files:
   - `adapter_config.json`
   - `adapter_model.safetensors` or `adapter_model.bin`
3. Check the console logs for specific error messages
4. Verify file permissions

### Issue: "Base model not found"

**Problem**: Base model directory is missing or empty

**Solution:**
```bash
python setup_models.py
```

### Issue: "LoRA adapter not found"

**Problem**: LoRA adapter not trained or missing

**Solution:**
```bash
python train_lora.py --dataset_file clickbait_mverdhei.csv --epochs 5
```

### Issue: Port 8000 already in use

**Problem**: Another service is using port 8000

**Solutions:**
1. Stop the other service
2. Use a different port:
   ```bash
   uvicorn app.main:app --port 8001
   ```
3. Or modify `run.py` to use a different port

### Issue: Out of memory (GPU)

**Problem**: GPU memory insufficient

**Solution:**
- The model will automatically fall back to CPU
- If you want to force CPU, set environment variable:
  ```bash
  export CUDA_VISIBLE_DEVICES=""
  python run.py
  ```

### Issue: Slow inference

**Problem**: Running on CPU instead of GPU

**Solutions:**
1. Check if GPU is available: The logs will show device info
2. Ensure CUDA is properly installed
3. CPU inference is slower but works fine

## Running in Production

### Option 1: Using Gunicorn with Uvicorn Workers

```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Option 2: Using Docker (create Dockerfile)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Option 3: Systemd Service (Linux)

Create `/etc/systemd/system/clickbait-api.service`:

```ini
[Unit]
Description=Clickbait Detection API
After=network.target

[Service]
User=your-user
WorkingDirectory=/path/to/clickbait
ExecStart=/usr/bin/python3 run.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable clickbait-api
sudo systemctl start clickbait-api
```

## Monitoring and Logs

### View Logs

The API logs to console. For production, redirect to a log file:

```bash
python run.py > api.log 2>&1
```

### Check API Status

```bash
curl http://localhost:8000/health
```

### Monitor Performance

Use the `/docs` endpoint to test and monitor response times.

## Next Steps

1. ✅ Test the API with various article titles
2. ✅ Integrate into your application
3. ✅ Set up production deployment
4. ✅ Monitor performance and accuracy
5. ✅ Fine-tune the model if needed

## Quick Reference Commands

```bash
# Start API
python run.py

# Test with curl
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"title": "Test title", "content": ""}'

# Check health
curl http://localhost:8000/health

# View API docs
# Open: http://localhost:8000/docs
```

## Support

If you encounter issues:
1. Check the console logs for error messages
2. Verify all model files are present
3. Ensure dependencies are installed
4. Check the troubleshooting section above



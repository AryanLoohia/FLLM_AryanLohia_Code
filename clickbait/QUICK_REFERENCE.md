# Quick Reference Card

## 🚀 Start the API

```bash
python run.py
```

## 🔗 Access Points

- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Root**: http://localhost:8000/

## 📡 Test the API

### Browser (Easiest)
1. Go to http://localhost:8000/docs
2. Click `/analyze` → "Try it out"
3. Enter JSON and click "Execute"

### Python
```python
import requests
response = requests.post(
    "http://localhost:8000/analyze",
    json={"title": "Your title", "content": ""}
)
print(response.json())
```

### cURL
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"title": "Your title", "content": ""}'
```

### Test Script
```bash
python test_api.py
```

## 📝 Request Format

```json
{
  "title": "Article title",
  "content": "Article content (optional)"
}
```

## 📊 Response Format

```json
{
  "score": 0.85,
  "label": "clickbait",
  "explanation": "Explanation text..."
}
```

## 🛠️ Common Commands

```bash
# Start API
python run.py

# Test API
python test_api.py

# Check health
curl http://localhost:8000/health

# Train model
python train_lora.py --dataset_file clickbait_mverdhei.csv --epochs 5
```

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Port in use | Use `--port 8001` |
| Models not found | Check `models/` directories |
| Pipeline error | Check console logs |
| Slow inference | Normal on CPU |

## 📚 Full Documentation

- **Running Guide**: [HOW_TO_RUN.md](HOW_TO_RUN.md)
- **Training Guide**: [TRAINING_GUIDE.md](TRAINING_GUIDE.md)
- **Complete Guide**: [RUNNING_GUIDE.md](RUNNING_GUIDE.md)



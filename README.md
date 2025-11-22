# Nihongo Breakdown Backend

FastAPI backend service for Japanese sentence analysis using Vertex AI.

## Prerequisites

1. **Python 3.10+** installed
2. **Google Cloud SDK** installed and authenticated
3. **GCP Project** with Vertex AI API enabled
4. **Application Default Credentials** configured:
   ```bash
   gcloud auth application-default login
   ```

## Setup

1. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and set:
   - `VERTEX_PROJECT_ID` - Your GCP project ID
   - `VERTEX_LOCATION` - Region (default: asia-northeast1)
   - `VERTEX_MODEL` - Model name (default: gemini-1.5-flash)

## Running Locally

### Option 1: Using the run script (Linux/Mac)
```bash
chmod +x run_local.sh
./run_local.sh
```

### Option 2: Using uvicorn directly
```bash
# Load environment variables first
export $(cat .env | grep -v '^#' | xargs)

# Run the server
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

### Option 3: Using Python directly
```bash
python main.py
```

The server will start at `http://localhost:8080`

## Testing the Backend

### Quick Test (3 Steps)

1. **Start the server** (in one terminal):
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8080 --reload
   ```

2. **Test health check** (in another terminal or browser):
   ```bash
   curl http://localhost:8080/health
   ```
   Or open in browser: http://localhost:8080/health
   
   Expected: `{"status": "healthy"}`

3. **Test analyze endpoint**:
   ```bash
   curl -X POST http://localhost:8080/analyze -H "Content-Type: application/json" -d "{\"sentence\": \"仕事を始めます\"}"
   ```

### Detailed Testing Options

#### Option 1: Using the Python test script (Recommended)
```bash
# Install requests if not already installed
pip install requests

# Run the test script
python test_backend.py
```

#### Option 2: Using curl (Linux/Mac/Git Bash)
```bash
# Health check
curl http://localhost:8080/health

# Analyze endpoint
curl -X POST http://localhost:8080/analyze \
  -H "Content-Type: application/json" \
  -d '{"sentence": "仕事を始めます"}'
```

#### Option 3: Using Windows batch script
```bash
test_backend.bat
```

#### Option 4: Using Python requests interactively
```python
import requests

# Health check
response = requests.get("http://localhost:8080/health")
print(response.json())

# Analyze
response = requests.post(
    "http://localhost:8080/analyze",
    json={"sentence": "仕事を始めます"}
)
print(response.json())
```

#### Option 5: Using the Interactive API Docs
Open in browser: http://localhost:8080/docs

This provides a Swagger UI where you can test endpoints directly in the browser.

### 3. Expected Response Format
```json
{
  "translation": "I will start work.",
  "words": [
    {"word": "仕事", "reading": "しごと", "meaning": "work"},
    {"word": "を", "type": "particle", "meaning": "object marker"},
    {"word": "始めます", "reading": "はじめます", "meaning": "to start"}
  ],
  "grammar": "Verb (ます-form) used for polite statements.",
  "kanji": [
    {"kanji": "仕", "meaning": "to serve", "onyomi": "シ"},
    {"kanji": "事", "meaning": "thing", "onyomi": "ジ"},
    {"kanji": "始", "meaning": "begin", "onyomi": "シ", "kunyomi": "はじ"}
  ],
  "politeness": "polite (丁寧語)"
}
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc

## Troubleshooting

### Error: VERTEX_PROJECT_ID not set
- Make sure `.env` file exists and contains `VERTEX_PROJECT_ID`
- Or set environment variables manually before running

### Error: Authentication failed
- Run: `gcloud auth application-default login`
- Ensure your GCP project has Vertex AI API enabled

### Error: Module not found
- Install dependencies: `pip install -r requirements.txt`
- Make sure you're in the `backend` directory

### Error: Port already in use
- Change the port: `uvicorn main:app --port 8081`
- Or stop the process using port 8080

## Deployment to Cloud Run

```bash
gcloud run deploy nihongo-backend \
  --source . \
  --region asia-northeast1 \
  --set-env-vars VERTEX_PROJECT_ID=your-project-id,VERTEX_LOCATION=asia-northeast1,VERTEX_MODEL=gemini-1.5-flash
```


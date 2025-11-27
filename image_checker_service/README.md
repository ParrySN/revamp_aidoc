# Image Quality Checker Service

Standalone FastAPI service for checking image quality using TensorFlow Lite model.

## Classes

- `Mis Orientation` - Image is not properly oriented
- `Non Standard` - Image does not meet quality standards
- `Others` - Other quality issues
- `Standard` - Image meets quality standards

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### Docker Deployment

```bash
# Build the image
docker build -t image-quality-checker .

# Run the container
docker run -d -p 8000:8000 --name image-quality-checker image-quality-checker

# Check logs
docker logs image-quality-checker

# Stop the container
docker stop image-quality-checker
```

## API Endpoints

### GET /

Welcome message and service info

### GET /health

Health check endpoint

```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### GET /classes

Get available quality classes

```json
{
  "classes": ["Mis Orientation", "Non Standard", "Others", "Standard"]
}
```

### POST /check

Check image quality via file upload

```bash
curl -X POST http://localhost:8000/check \
  -F "image=@/path/to/image.jpg"
```

Response:

```json
{
  "success": true,
  "class_id": 3,
  "class_name": "Standard",
  "confident": 0.98
}
```

### POST /check/base64

Check image quality via base64 encoded image

```bash
curl -X POST http://localhost:8000/check/base64 \
  -H "Content-Type: application/json" \
  -d '{"image_base64": "base64_encoded_string_here"}'
```

Response:

```json
{
  "success": true,
  "class_id": 3,
  "class_name": "Standard",
  "confident": 0.98
}
```

## Model Details

- **Framework**: TensorFlow Lite
- **Input Size**: 256x256 RGB
- **Output**: 4 classes with confidence scores
- **Model File**: `imageQualityChecker.tflite`

## Requirements

- Python 3.11+
- FastAPI
- TensorFlow
- Pillow (PIL)
- NumPy

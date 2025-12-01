# AiDoc - Medical Image Analysis System

A web application for analyzing medical lesion images with AI-powered quality checks and consent tracking.

## What Does It Do?

- 📸 Upload medical lesion images through a simple web interface
- 🤖 Automatically check image quality using AI (TensorFlow Lite)
- ✅ Track patient consent for GDPR compliance
- 🗄️ Store everything securely in MySQL database
- 📊 View audit logs to see who consented and when

## Getting Started

### What You Need

- Python 3.11 or newer
- MySQL 8.0 or newer
- A few minutes to set up

### Installation Steps

**1. Get the code**

```bash
git clone <repository-url>
cd revamp_aidoc
```

**2. Set up Python environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**3. Install required packages**

```bash
pip install -r requirements.txt
```

**4. Configure your database**

Open `aidoc/core/config.py` and change these settings:

```python
DB_HOST = 'localhost'        # Your MySQL server
DB_USER = 'root'             # Your MySQL username
DB_PASSWORD = 'root'         # Your MySQL password
```

**5. Start the app**

```bash
python app.py
```

**6. Open in your browser**

- Main site: http://localhost:5000/submission/upload
- API: http://localhost:5000/api/v1/

## How to Use

### Upload Images (Web)

1. Go to http://localhost:5000/submission/upload
2. Select a lesion image
3. Check the consent box
4. Click submit

### Upload Images (API)

```bash
curl -X POST http://localhost:5000/api/v1/submissions/ \
  -F "lesion_image=@image.png" \
  -F "consent=true" \
  -F "patient_id=123"
```

### Check Consent History

```bash
curl http://localhost:5000/api/v1/submissions/audit/consent
```

## Project Organization

```
revamp_aidoc/
├── aidoc/
│   ├── api/              # API endpoints (REST)
│   ├── core/             # Database & config
│   ├── domain/           # Business logic
│   ├── frontend/         # Web pages
│   ├── static/           # CSS, JavaScript
│   └── templates/        # HTML files
├── app.py                # Start here
└── requirements.txt      # Python packages needed
```

## Technology

- **Backend**: Flask (Python web framework)
- **Database**: MySQL
- **AI**: TensorFlow Lite (image quality)
- **Image Processing**: Pillow

## Configuration

Edit `aidoc/core/config.py` to change settings:

```python
# Database (change these to your values)
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'root'

# Upload limits
MAX_CONTENT_LENGTH = 15 * 2**20  # 15MB max file size

# AI versions
AI_LESION_VER = '2.0'
AI_QUALITY_VER = '1.3'
```

## Consent Tracking

The app won't accept submissions without explicit consent:

- ✅ User must check the consent box
- ✅ System records exactly when they consented
- ✅ You can't change consent records (audit trail)
- ✅ View all consent history via API

## Need Help?

- Check [SETUP_CONSENT.md](SETUP_CONSENT.md) for detailed consent setup
- Make sure MySQL is running
- Make sure you activated the virtual environment
- Check that database credentials in `config.py` are correct

# AiDoc - AI-Powered Medical Image Analysis System

A Flask-based web application for medical lesion image submission and quality analysis with consent tracking.

## Features

- 📸 **Lesion Image Upload** - Web interface for uploading medical images
- 🤖 **AI Quality Check** - TensorFlow Lite model for image quality assessment
- ✅ **Consent Tracking** - GDPR-compliant consent management with audit trails
- 🗄️ **MySQL Database** - Persistent storage with SQLAlchemy ORM
- 🔒 **Secure API** - RESTful API endpoints with validation
- 📊 **Audit Logs** - Complete consent and submission tracking

## Quick Start

### Prerequisites

- Python 3.11+
- MySQL 8.0+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd revamp_aidoc
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database**
   ```bash
   cp .env.example .env
   # Edit .env with your MySQL credentials
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Web Interface: http://localhost:5001/submission/upload
   - API Endpoint: http://localhost:5001/api/v1/

## Project Structure

```
revamp_aidoc/
├── aidoc/
│   ├── api/              # REST API endpoints
│   ├── core/             # Core configuration (DB, config)
│   ├── domain/           # Business logic layer
│   │   ├── models/       # Database models
│   │   ├── repositories/ # Data access layer
│   │   └── services/     # Business services
│   ├── frontend/         # Web blueprints
│   ├── static/           # CSS, JS assets
│   ├── templates/        # HTML templates
│   └── utils/            # Helper utilities
├── app.py                # Application entry point
├── requirements.txt      # Python dependencies
└── .env.example          # Environment variables template
```

## API Documentation

### Create Submission
```bash
POST /api/v1/submissions/
Content-Type: multipart/form-data

Parameters:
- lesion_image: File (required)
- consent: Boolean (required, must be true)
- patient_id: String (optional)
```

### Get Consent Audit Log
```bash
GET /api/v1/submissions/audit/consent
```

For detailed API documentation, see [SETUP_CONSENT.md](SETUP_CONSENT.md)

## Tech Stack

- **Backend**: Flask 2.3+
- **Database**: MySQL with SQLAlchemy ORM
- **ML**: TensorFlow 2.20+ (TFLite)
- **Image Processing**: Pillow
- **Frontend**: HTML5, CSS3, JavaScript

## Configuration

Create a `.env` file with:

```env
DB_HOST=localhost
DB_DATABASE=aidoc_development
DB_USER=root
DB_PASSWORD=your_password
```

## Development

### Running Tests
```bash
# Add test commands here
```

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions

## Consent Tracking

This system implements GDPR-compliant consent management:

- ✅ Explicit consent required
- ✅ Timestamped consent records
- ✅ Immutable consent trail
- ✅ Audit log API
- ✅ Backend validation

See [SETUP_CONSENT.md](SETUP_CONSENT.md) for details.

## License

[Add your license here]

## Contributors

[Add contributors here]

## Support

For issues or questions, please contact the development team.

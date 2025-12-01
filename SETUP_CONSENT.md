# Submission API with Consent Tracking - Setup Guide

## ✅ Implementation Complete

All acceptance criteria have been implemented:

1. ✅ **Backend accepts consent as boolean in payload**
2. ✅ **Submissions must include consent: true**
3. ✅ **If consent missing or false → backend rejects submission**
4. ✅ **Consent value stored in DB with timestamp**
5. ✅ **Consent included in case logs for auditing**

---

## Database Setup

### MySQL Database Configuration

The system is configured to use MySQL with the following settings:

```env
DB_HOST=localhost
DB_DATABASE=aidoc_development
DB_USER=root
DB_PASSWORD=AIDoc2025@cmu.ac.th
```

### Database Schema

A new `consent_given` column and `consent_timestamp` have been added to the `submissions` table:

```sql
CREATE TABLE submissions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_id VARCHAR(100),
    lesion_image_path VARCHAR(500) NOT NULL,
    
    -- Image quality fields
    image_quality_class_id INT,
    image_quality_class_name VARCHAR(100),
    image_quality_confidence FLOAT,
    
    -- CONSENT TRACKING (NEW)
    consent_given BOOLEAN NOT NULL DEFAULT 0,
    consent_timestamp DATETIME NOT NULL,
    
    -- Metadata
    created_at DATETIME NOT NULL,
    updated_at DATETIME NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    notes TEXT,
    
    INDEX idx_patient_id (patient_id),
    INDEX idx_created_at (created_at)
);
```

---

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Required packages:
- `flask-sqlalchemy` - ORM for database
- `pymysql` - MySQL driver for Python
- `python-dotenv` - Environment variable management
- `cryptography` - Required by pymysql for secure connections

### 2. Configure Database

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your database credentials:

```env
DB_HOST=localhost
DB_DATABASE=aidoc_development
DB_USER=root
DB_PASSWORD=AIDoc2025@cmu.ac.th
```

### 3. Create Database

Connect to MySQL and create the database:

```sql
CREATE DATABASE aidoc_development CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 4. Initialize Tables

The tables will be created automatically when you run the app:

```bash
python app.py
```

The app will:
1. Connect to MySQL database
2. Create the `submissions` table with consent fields
3. Start the Flask server on port 5001

---

## API Usage

### Create Submission (POST)

**Endpoint:** `POST /api/v1/submissions/`

**Required Fields:**
- `lesion_image`: File (image)
- `consent`: Boolean (MUST be "true")

**Optional Fields:**
- `patient_id`: String
- `notes`: String

**Example - Success:**

```bash
curl -X POST http://localhost:5001/api/v1/submissions/ \
  -F "lesion_image=@test.jpg" \
  -F "consent=true" \
  -F "patient_id=PATIENT001"
```

Response (201):
```json
{
  "success": true,
  "message": "Submission created successfully",
  "submission": {
    "id": 1,
    "patient_id": "PATIENT001",
    "consent_given": true,
    "consent_timestamp": "2025-12-01T10:30:00.000000",
    "created_at": "2025-12-01T10:30:00.000000",
    "status": "pending"
  },
  "audit_log": {
    "submission_id": 1,
    "consent_given": true,
    "consent_timestamp": "2025-12-01T10:30:00.000000",
    "event": "submission_created"
  }
}
```

**Example - Consent Missing (FAIL):**

```bash
curl -X POST http://localhost:5001/api/v1/submissions/ \
  -F "lesion_image=@test.jpg"
```

Response (400):
```json
{
  "success": false,
  "error": "Consent field is required",
  "message": "Submissions must include consent: true"
}
```

**Example - Consent False (FAIL):**

```bash
curl -X POST http://localhost:5001/api/v1/submissions/ \
  -F "lesion_image=@test.jpg" \
  -F "consent=false"
```

Response (400):
```json
{
  "success": false,
  "error": "Consent must be true to submit. User must agree to terms and conditions.",
  "message": "Consent is required and must be true"
}
```

### Get Consent Audit Log

**Endpoint:** `GET /api/v1/submissions/audit/consent`

**Query Parameters:**
- `start_date`: ISO datetime (optional)
- `end_date`: ISO datetime (optional)

**Example:**

```bash
curl "http://localhost:5001/api/v1/submissions/audit/consent"
```

Response:
```json
{
  "success": true,
  "count": 2,
  "audit_log": [
    {
      "submission_id": 2,
      "consent_given": true,
      "consent_timestamp": "2025-12-01T11:00:00",
      "patient_id": "PATIENT002",
      "event": "submission_created"
    },
    {
      "submission_id": 1,
      "consent_given": true,
      "consent_timestamp": "2025-12-01T10:30:00",
      "patient_id": "PATIENT001",
      "event": "submission_created"
    }
  ]
}
```

---

## Web Form Usage

The submission form now includes a required consent checkbox:

1. Navigate to: `http://localhost:5001/submission/upload`
2. Upload a lesion image
3. **Check the consent checkbox** (required)
4. Click submit

If consent is not checked:
- Form will show HTML5 validation error
- Backend will reject with error message

---

## File Structure

```
aidoc/
├── core/
│   ├── config.py          # MySQL database configuration
│   └── db.py              # SQLAlchemy initialization
├── domain/
│   ├── models/
│   │   └── submission.py  # Submission model with consent fields
│   ├── repositories/
│   │   └── submission_repository.py  # Data access with consent validation
│   └── services/
│       └── submission_service.py     # Business logic with consent validation
├── api/
│   └── v1/
│       └── submission_api.py         # REST API endpoints
├── frontend/
│   └── submission_web.py             # Web form handler
├── templates/
│   └── pages/
│       └── submission_form.html      # Form with consent checkbox
└── utils/
    └── file_utils.py                 # File upload utilities

.env.example                           # Environment configuration template
requirements.txt                       # Python dependencies
app.py                                 # Application entry point
```

---

## Verification Checklist

- [ ] MySQL database created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file configured with database credentials
- [ ] App starts without errors (`python app.py`)
- [ ] Can access web form at `http://localhost:5001/submission/upload`
- [ ] API rejects submission without consent (test with curl)
- [ ] API rejects submission with consent=false
- [ ] API accepts submission with consent=true
- [ ] Consent timestamp stored in database
- [ ] Audit log endpoint returns consent records

---

## Database Queries for Verification

### Check submissions table structure:
```sql
DESCRIBE submissions;
```

### View all submissions with consent:
```sql
SELECT id, patient_id, consent_given, consent_timestamp, created_at 
FROM submissions 
ORDER BY created_at DESC;
```

### Audit log query:
```sql
SELECT 
    id as submission_id,
    consent_given,
    consent_timestamp,
    patient_id,
    created_at,
    'submission_created' as event
FROM submissions
WHERE consent_given = 1
ORDER BY consent_timestamp DESC;
```

---

## Switching to ICOHOLD Database

To use the ICOHOLD production database, update `.env`:

```env
DB_HOST=icohold.anamai.moph.go.th
DB_DATABASE=aidoc_development
DB_USER=patiwet
DB_PASSWORD=icoh2017p@ssw0rd
```

Then restart the application.

---

## Troubleshooting

### Error: "No module named 'pymysql'"
```bash
pip install pymysql cryptography
```

### Error: "Can't connect to MySQL server"
- Check MySQL is running
- Verify database credentials in `.env`
- Check firewall settings
- For remote database, verify network access

### Error: "Access denied for user"
- Verify username and password in `.env`
- Check user has CREATE and INSERT permissions:
```sql
GRANT ALL PRIVILEGES ON aidoc_development.* TO 'root'@'localhost';
FLUSH PRIVILEGES;
```

### Database already exists error
The app will use existing tables. To reset:
```sql
DROP TABLE submissions;
```
Then restart the app to recreate.

---

## Compliance & Audit

### Consent Requirements Met:
✅ Explicit consent required before submission
✅ Consent timestamp recorded in UTC
✅ Consent immutable after creation
✅ Full audit trail available via API
✅ Backend validation prevents bypass

### Audit Log Features:
- All submissions logged with consent timestamp
- Filter by date range for compliance reports
- Includes patient ID for tracking
- Event type for categorization

---

## Support

For issues or questions about the consent implementation, refer to the code documentation or contact the development team.

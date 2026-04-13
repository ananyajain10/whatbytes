

### Prerequisites
- **Python 3.10+**
- **Docker** (for PostgreSQL, optional)
- **uv** (optional, for faster dependency installation) or pip

### Installation (with SQLite)

1. **Clone/Download the project**
   ```bash
   cd healthcare-backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
  
   uv venv && uv sync
   ```

4. **Setup database**
   ```bash
   python manage.py migrate
   ```

5. **Create admin user (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

   Server will run at: `http://localhost:8000`

### Installation (with PostgreSQL via Docker)

1. **Start PostgreSQL database**
   ```bash
   docker-compose up -d
   ```

2. **Create virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate
   
   ```

3. **Update .env to use PostgreSQL**
   ```bash
   DB_ENGINE=django.db.backends.postgresql
   DB_NAME=healthcare_db
   DB_USER=postgres
   DB_PASSWORD=postgres_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

## 📚 API Documentation

Access interactive API documentation:
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 🔐 Authentication Endpoints

### Register New User
```bash
POST /api/auth/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "name": "John Doe",
  "password": "SecurePass123",
  "password_confirm": "SecurePass123"
}

Response 201:
{
  "message": "User registered successfully.",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2026-04-13T...",
    "updated_at": "2026-04-13T..."
  },
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Login
```bash
POST /api/auth/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123"
}

Response 200:
{
  "message": "Login successful.",
  "user": { ... },
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Refresh Access Token
```bash
POST /api/auth/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}

Response 200:
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

## 📊 Patient Endpoints

All patient endpoints require JWT authentication via `Authorization: Bearer {access_token}` header.

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/patients/` | Create patient |
| GET | `/api/patients/` | List your patients |
| GET | `/api/patients/{id}/` | Get patient details |
| PUT | `/api/patients/{id}/` | Update patient |
| DELETE | `/api/patients/{id}/` | Delete patient |

### Example: Create Patient
```bash
POST /api/patients/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name": "Jane Smith",
  "email": "jane@example.com",
  "phone": "(555) 123-4567",
  "date_of_birth": "1990-05-15",
  "gender": "F",
  "address": "123 Main St, City",
  "medical_history": "Allergic to penicillin"
}
```

### Example: Create Doctor
```bash
POST /api/doctors/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name": "Dr. Sarah Smith",
  "email": "sarah@hospital.com",
  "phone": "(555) 987-6543",
  "specialization": "Cardiology",
  "license_number": "MD-12345",
  "experience_years": 10,
  "address": "456 Hospital Ave"
}
```

## 🔗 Mapping Endpoints

All mapping endpoints require JWT authentication.

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/mappings/` | Assign doctor to patient |
| GET | `/api/mappings/` | List your mappings |
| GET | `/api/mappings/by-patient/{patient_id}/` | Get patient's doctors |
| DELETE | `/api/mappings/{id}/` | Remove assignment |

### Example: Assign Doctor to Patient
```bash
POST /api/mappings/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "patient": 1,
  "doctor": 1,
  "assignment_reason": "Regular checkup"
}
```

## 🏗️ Project Structure

```
healthcare-backend/
├── manage.py                    # Django CLI
├── pyproject.toml               # Dependency management
├── uv.lock                      # Lock file (auto-generated)
├── .env                         # Configuration (not in git)
├── .env.example                 # Configuration template
├── docker-compose.yml           # PostgreSQL setup
├── README.md                    # This file
│
├── core/                        # Django project settings
│   ├── settings.py             # Configuration
│   ├── urls.py                 # Root URL routing
│   ├── wsgi.py
│   └── asgi.py
│
├── common/                      # Shared utilities
│   ├── permissions.py          # Custom permissions (IsPatientOwner)
│   ├── pagination.py           # Pagination classes
│   ├── validators.py           # Custom validators
│   └── ...
│
├── accounts/                    # User authentication
│   ├── models.py               # CustomUser model
│   ├── views.py                # Register, Login, Refresh views
│   ├── serializers.py          # User serializers (with validation)
│   ├── urls.py                 # Auth endpoints
│   └── migrations/
│
├── patients/                    # Patient management
│   ├── models.py               # Patient model
│   ├── views.py                # PatientViewSet (CRUD)
│   ├── serializers.py          # Patient serializers (with validation)
│   ├── urls.py                 # Patient endpoints
│   └── migrations/
│
├── doctors/                     # Doctor management
│   ├── models.py               # Doctor model
│   ├── views.py                # DoctorViewSet (CRUD)
│   ├── serializers.py          # Doctor serializers (with validation)
│   ├── urls.py                 # Doctor endpoints
│   └── migrations/
│
└── mappings/                    # Patient-Doctor mappings
    ├── models.py               # PatientDoctorMapping model
    ├── views.py                # MappingViewSet (CRUD)
    ├── serializers.py          # Mapping serializers (with validation)
    ├── urls.py                 # Mapping endpoints
    └── migrations/
```

## 🔒 Database Models

### CustomUser
- **id**: Primary key
- **email**: Unique, used for login
- **name**: User's full name
- **password**: Hashed password
- **created_at, updated_at**: Timestamps

### Patient
- **id**: Primary key
- **created_by**: FK to CustomUser (patient owner)
- **name, email, phone**: Contact info
- **date_of_birth, gender, address**: Personal info
- **medical_history**: Notes
- **created_at, updated_at**: Timestamps

### Doctor
- **id**: Primary key
- **name, email, phone**: Contact info
- **specialization**: Medical specialty
- **license_number**: Unique medical license
- **experience_years**: Years of experience
- **address**: Office address
- **created_at, updated_at**: Timestamps

### PatientDoctorMapping
- **id**: Primary key
- **patient**: FK to Patient
- **doctor**: FK to Doctor
- **assignment_reason**: Why doctor assigned
- **assigned_date, created_at**: Timestamps
- **Constraint**: (patient, doctor) unique together

## ⚙️ Configuration (.env)

```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Database - SQLite (default)
DB_ENGINE=django.db.backends.sqlite3

# OR Database - PostgreSQL
DB_ENGINE=django.db.backends.postgresql
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=postgres_password
DB_HOST=localhost
DB_PORT=5432

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# JWT
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_LIFETIME=300        # 5 minutes
JWT_REFRESH_TOKEN_LIFETIME=86400     # 24 hours
```

## 🧪 Testing API Endpoints

### Using cURL
```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","name":"Test User","password":"pass123","password_confirm":"pass123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"pass123"}'

# Create patient (use token from register/login)
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"name":"Jane Doe","email":"jane@example.com","phone":"5551234567","date_of_birth":"1990-01-15","gender":"F","address":"123 Main St","medical_history":"None"}'
```

### Using Swagger UI
1. Go to http://localhost:8000/api/docs/
2. Click "Authorize" button
3. Paste your access token
4. Try endpoints interactively

## 🔄 Development Commands

```bash
# Create migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# Run tests
python manage.py test

# Reset database (WARNING: deletes all data)
python manage.py flush

# Access admin panel
# http://localhost:8000/admin/
```

## 🐳 Docker Compose Commands

```bash
# Start PostgreSQL
docker-compose up -d

# Stop PostgreSQL
docker-compose down

# View logs
docker-compose logs -f

# Access PostgreSQL directly
docker-compose exec db psql -U postgres -d healthcare_db
```

## 🔐 Security Features

✅ JWT authentication with access/refresh tokens
✅ Email-based user identification (not username)
✅ Password hashing with Django validators
✅ User-specific data isolation (can't access other users' patients)
✅ Email and license number uniqueness constraints
✅ CORS configuration for frontend integration
✅ Field validation (email format, phone format, age bounds)
✅ Duplicate mapping prevention
✅ Permission classes for endpoint protection

## 📡 Validation

### Patient Validation
- **name**: Non-empty string, required
- **email**: Valid email format, required
- **phone**: At least 10 digits, optional
- **date_of_birth**: Must be in past, required
- **gender**: One of M/F/O, required
- **address**: Optional
- **medical_history**: Optional

### Doctor Validation
- **name**: Non-empty string, required
- **email**: Valid email, unique, required
- **phone**: At least 10 digits, optional
- **specialization**: Non-empty, required
- **license_number**: Unique, required
- **experience_years**: Non-negative integer, required
- **address**: Optional

## 🚀 Deployment Checklist

For production deployment:

```bash
# 1. Create .env from .env.example
cp .env.example .env

# 2. Update .env with production values
# - Set DEBUG=False
# - Set strong SECRET_KEY
# - Configure ALLOWED_HOSTS
# - Update CORS_ALLOWED_ORIGINS
# - Setup PostgreSQL credentials

# 3. Run migrations
python manage.py migrate

# 4. Collect static files
python manage.py collectstatic

# 5. Use production WSGI server
# gunicorn core.wsgi:application

# 6. Setup HTTPS/SSL certificate
# 7. Configure firewall and security groups
# 8. Setup monitoring and logging
```

## 📖 Additional Documentation

- **[QUICK_START.md](QUICK_START.md)** - Quick reference for commands
- **[API_TESTING_GUIDE.md](API_TESTING_GUIDE.md)** - Full endpoint documentation
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Technical details

## 🆘 Troubleshooting

**Port Already in Use**
```bash
python manage.py runserver 8080
```

**Database Issues**
```bash
python manage.py migrate
# Or reset:
python manage.py flush
python manage.py migrate
```

**JWT Token Expired**
- Use refresh endpoint to get new access token
- Check JWT_ACCESS_TOKEN_LIFETIME in settings



**PostgreSQL Connection Failed**
- Ensure Docker container is running: `docker-compose ps`
- Check .env DB credentials match docker-compose.yml
- Test connection: `psql -U postgres -h localhost -d healthcare_db`

## 📝 Version History

**v2.0** (Current)
- Switched to JWT authentication (djangorestframework-simplejwt)
- Added drf-spectacular for OpenAPI/Swagger documentation
- Migrated to pyproject.toml + uv for dependency management
- Added PostgreSQL Docker Compose setup
- Enhanced serializer validation across all apps
- Created common app for shared utilities
- Improved error messages and validation

**v1.0**
- Initial release with Token authentication
- Token-based API authentication
- SQLite database
- Basic CRUD endpoints

## 📄 License

This project is provided for educational and development purposes.

---

**Status**: ✅ Production Ready | **Version**: 2.0 | **Last Updated**: 2026-04-13

For questions or support, refer to the documentation files or create an issue.

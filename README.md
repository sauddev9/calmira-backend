# Calmira Backend - FastAPI Application

## 📋 API Endpoints

- `POST /auth/signup` - Create new user account
- `POST /auth/login` - User login with JWT token
- `GET /api/me` - Get authenticated user profile
- `POST /api/uploads` - Upload files (PDF/JPG/PNG, ≤10MB)
- `GET /api/uploads` - List user's uploaded files
- `DELETE /api/uploads/{id}` - Delete uploaded file
- `POST /api/symptoms` - AI-powered symptom analysis

## 🛠️ Setup & Installation

### Option 1: Quick Start (Recommended)

This setup uses the existing PostgreSQL database which is hosted on Railway and Cloudinary for media files.

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd calmira-backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   
   Create a `.env` file in the root directory:
   ```env
   # Database Configuration (Railway PostgreSQL)
   DATABASE_URL=postgresql://postgres:qpWjLZiVHVhyZIIlszjKISXwHQRXebPN@tramway.proxy.rlwy.net:43203/railway
   
   # JWT Configuration
   JWT_SECRET_KEY=34a49105685425338bd76601755b5d1f
   
   # Admin Configuration
   ADMIN_EMAIL=calmira@gmail.com
   ADMIN_USERNAME=admin
   ADMIN_PASSWORD=admin123
   
   # Cloudinary Configuration
   CLOUDINARY_CLOUD_NAME=dppomdhkb
   CLOUDINARY_API_KEY=361968141834639
   CLOUDINARY_API_SECRET=5ShOxHOvhUIxJwftLtXM5wi74Sw
   
   # OpenAI Configuration (optional)
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the API**
   - API Base URL: http://localhost:8000

### Option 2: Local PostgreSQL Setup

If you want to set up your own PostgreSQL database locally:



1. **Create database**
   ```sql
   CREATE DATABASE calmira;
   CREATE USER calmira_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE calmira TO calmira_user;
   ```

2. **Update database URL**
   
   Modify `app/core/auth_config.py` or set in `.env`:
   ```env
   DATABASE_URL=postgresql://calmira_user:your_password@localhost:5432/calmira
   ```

3. **Run database migrations**
   ```bash
   # Initialize Alembic (if not already done)
   alembic init alembic
   
   # Run migrations
   alembic upgrade head
   ```

4. **Create database tables**
   
   The tables will be created automatically, or you can run this SQL:
   ```sql
   -- Users table
   CREATE TABLE users (
       id SERIAL PRIMARY KEY,
       username VARCHAR(50) UNIQUE NOT NULL,
       email VARCHAR(255) UNIQUE NOT NULL,
       password_hash VARCHAR(255) NOT NULL,
       role INTEGER NOT NULL DEFAULT 20
   );
   
   -- Uploads table
   CREATE TABLE uploads (
       id SERIAL PRIMARY KEY,
       user_id VARCHAR(50) NOT NULL,
       filename VARCHAR(255) NOT NULL,
       storage_url TEXT NOT NULL
   );
   
   -- Create indexes
   CREATE INDEX ix_users_username ON users(username);
   CREATE INDEX ix_users_email ON users(email);
   CREATE INDEX ix_uploads_user_id ON uploads(user_id);
   ```

## 🔧 Configuration

### Database Configuration

To use your own PostgreSQL database, update the `DATABASE_URL` in:
- `.env` file (recommended), or
- `app/core/auth_config.py`

## Built By Saud
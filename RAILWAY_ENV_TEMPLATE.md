# Railway Environment Variables Template

Copy and paste these variables into your Railway project dashboard under the "Variables" section.

## Required Variables (MUST SET)

```
SECRET_KEY=your-super-secret-key-here-min-50-chars-django-insecure-xxxxxxxxxxxxxxxxxxxxx
DEBUG=False
ALLOWED_HOSTS=*.railway.app,yourdomain.com
POSTGRES_SSLMODE=require
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
CSRF_TRUSTED_ORIGINS=https://*.railway.app
```

## Auto-Provided by Railway

**DO NOT SET THESE** — Railway provides them automatically:
- `DATABASE_URL` — Railway PostgreSQL connection string (auto-generated)
- `PORT` — Default 8000 (auto-set)

## Steps to Deploy on Railway

1. **Go to your Railway project dashboard**
2. **Navigate to Variables tab** (or Environment Variables)
3. **Add each variable below** with the exact key and your custom value:

### Variable 1: SECRET_KEY
```
Key: SECRET_KEY
Value: django-insecure-change-me-to-a-random-string-at-least-50-characters-long
```
**Tip:** Generate a secure key:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Variable 2: DEBUG
```
Key: DEBUG
Value: False
```

### Variable 3: ALLOWED_HOSTS
```
Key: ALLOWED_HOSTS
Value: your-app-name.up.railway.app,yourdomain.com
```
Replace `your-app-name` with your Railway app name.

### Variable 4: POSTGRES_SSLMODE
```
Key: POSTGRES_SSLMODE
Value: require
```

### Variable 5: SECURE_SSL_REDIRECT
```
Key: SECURE_SSL_REDIRECT
Value: True
```

### Variable 6: SESSION_COOKIE_SECURE
```
Key: SESSION_COOKIE_SECURE
Value: True
```

### Variable 7: CSRF_COOKIE_SECURE
```
Key: CSRF_COOKIE_SECURE
Value: True
```

### Variable 8: CSRF_TRUSTED_ORIGINS
```
Key: CSRF_TRUSTED_ORIGINS
Value: https://your-app-name.up.railway.app,https://yourdomain.com
```

---

## What to Do After Setting Variables

1. **Trigger a deployment** (push a commit or redeploy in Railway)
2. **Railway will automatically run:**
   - `python manage.py migrate` (from Procfile)
   - Start Gunicorn on the configured PORT
3. **Create a superuser via Railway shell** (or add it later via admin):
   ```bash
   python manage.py createsuperuser
   ```

---

## Check if It Worked

- Visit `https://your-app-name.up.railway.app/` — should show login page
- Visit `https://your-app-name.up.railway.app/admin/` — should show Django admin login
- Check Railway logs for errors

---

## Local Testing (Before Deploying)

Create a `.env` file locally with these values to test:

```env
SECRET_KEY=django-insecure-your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgres://your-railway-db-user:password@your-railway-host:5432/railway
POSTGRES_SSLMODE=require
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
CSRF_TRUSTED_ORIGINS=http://localhost:8000
```

Then run:
```bash
python manage.py migrate
python manage.py runserver
```

# Event Booking API

Django, DRF, SimpleJWT, PostgreSQL, Redis, drf-spectacular, Docker Compose.

## Run
1. `cp .env.example .env`
2. `python -c "from django.core.management.utils import get_random_secret_key; print('SECRET_KEY=' + get_random_secret_key())" >> .env`
3. `docker compose run --rm web python manage.py makemigrations`
4. `docker compose up -d --build`
5. `docker compose exec web python manage.py createsuperuser`
6. `docker compose exec web python manage.py test events`

## Endpoints
- `/api/docs/`
- `/api/auth/register/`
- `/api/auth/token/`
- `/api/auth/token/refresh/`
- `/api/events/`
- `/api/bookings/`
# Backend Template

1. create venv and install:

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

2. initialize alembic (already provided here). To create migration:

alembic revision --autogenerate -m "create users"
alembic upgrade head

3. run server:

uvicorn app.main:app --reload

Notes:
- Change SECRET_KEY in .env or environment variables
- In production: set COOKIE_SECURE = True and use HTTPS
```

---

# Notes and rationale

- We use sync SQLAlchemy for maximum compatibility with Alembic and a straightforward `yield` dependency for sessions.
- Auth middleware reads JWT from cookie and sets `request.state.user` to the subject (user id). The dependency `get_current_user_from_request` maps that id to a DB user object using the yielded session.
- Password hashing via `passlib` (bcrypt).
- Keep middleware minimal: it does not perform expensive DB lookups per request (it stores the user id). If you prefer the middleware to fetch the user on each request, move DB access into the middleware and import a session (but avoid long DB locks in middleware).

---

# Next steps I can help with

- Make this template async (AsyncEngine + async session + Alembic async config).
- Add role-based permissions / scopes to JWT.
- Add refresh tokens and secure cookie rotation.
- Add tests and CI pipeline.

# End of template
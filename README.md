# Django Input→Output Demo

Simple Django project that accepts text input and returns processed output.

## Quick start

1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Start the server:
   ```bash
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000/ in your browser.

## What it does

- The homepage has a textarea for input.
- Submitting sends the text to `/process/`.
- Server processes the text by reversing it and converting to uppercase, then shows both original and processed text.

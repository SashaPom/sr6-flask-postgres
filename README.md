# Flask і PostgreSQL у Docker Compose

Сервіс створює та читає нотатки через `/notes`. Скопіюйте `.env.example` у `.env` і виконайте `docker compose up --build -d`. Відкрийте `http://127.0.0.1:8060/`.

Для локального Flask запустіть тільки БД через `docker compose up -d --wait db`, встановіть `requirements.txt` і виконайте `python app.py`. Команда `sh init_db.sh` повторно застосовує схему.

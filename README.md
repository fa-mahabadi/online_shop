# online_shop
online shop written with django 5

## Features 🚀 

- **Product & Catagory**
- **Order & Cart:** Session-based shopping cart
- **Payment:** Stripe Checkout
- **Product Recommender:** Redis-based recommandation
- **Async Task:** Send E-mail with *Celery*,*Rabbitmq*,*Flower*
- **Internationalization:** Support from english and persian
- **UI:** Style with Bootstrap & CSS

---

## Tech Stack 🛠️ 

- **Backend:** Python, Django
- **Front:** HTML, CSS, Bootstrap
- **Database:** Sqlite
- **Task Queue:** Celery, Redis, Rabbitmq
- **Payment:** Stripe Getway

---

## Installation ⚙️ 

### 1.Clone repository

```bash
git clone https://github.com/fa-mahabadi/shop_online.git
cd shop_online
```
### 2.Create & Active virtual environment

```bash
python -m venv venv

source venv/bin/activate (Linux)
venv\Scripts\activate (Windows)
```

### 3.Install dependencies

```bash
pip install -r requirements.txt
```

### 4.Create .env File 

create .env file & config stripe

```bash
STRIPE_PUBLISHABLE_KEY='YOUR PUBLISHABLE KEY'
STRIPE_SECRET_KEY='YOUR SECRET KEY'
STRIPE_WEBHOOK_SECRET='YOUR WEBHOOK KEY'
```

### 5.Run Migrates

```bash
python manage.py migrate
```
### 6.Run Server

```bash
python manage.py runserver
```

### 7.Run Celery Worker

```bash
celery -A online_shop worker -l info
```

### 8.Run Stripe CLI listener

```bash
stripe listen --forward-to http://127.0.0.1:8000/payment/webhook/
```

### 9.Run Redis Broker in Docker

```bash
docker run -it --rm --name redis -p 6379:6379 redis:7.2.4
```

### 10.Run Rabbitmq Broker in docker

```bash
docker run -it --rm --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```
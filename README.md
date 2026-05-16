# Shoe Shop 👟

Веб-приложение для интернет-магазина обуви, разработанное на Django.

## 🚀 Функционал проекта
* Просмотр каталога товаров (обуви)
* Подробная страница каждого товара
* Оформление и просмотр заказов (`zakaz_list`)
* Авторизация и регистрация пользователей (`login`)
* Панель администратора для управления товарами и заказами

## 🛠 Технологии
* **Backend:** Python 3.14+, Django
* **Database:** SQLite3
* **Frontend:** HTML5, CSS3

## 💻 Как запустить проект локально

### 1. Клонируйте репозиторий
```bash
git clone https://github.com
cd shoe_shop
```

### 2. Создайте и активируйте виртуальное окружение
* **Для Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
* **Для macOS/Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Установите зависимости
```bash
pip install django
```

### 4. Выполните миграции базы данных
```bash
python manage.py migrate
```

### 5. Запустите локальный сервер
```bash
python manage.py runserver
```
После этого откройте в браузере адрес: `http://127.0.0`

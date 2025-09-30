# Go_Djan_ClientBot

Go_Djan_ClientBot — это учебный проект, демонстрирующий архитектуру **Клиент-Сервер** на Python.  
Клиентом выступает Telegram-бот, а сервер реализован на Django REST Framework.

## 🚀 Архитектура
- **Клиент**: Telegram-бот (на `pyTelegramBotAPI`)  
- **Сервер**: Django REST API (Django REST Framework)  
- **База данных**: SQLite (по умолчанию)  
- Взаимодействие идёт по HTTP через JSON.

## 📌 Возможности
- `/register` — регистрация нового пользователя  
  - с проверкой уникального `nickname`
  - запрет на `nickname`, начинающийся с `/` или `Admin/admin`
- `/myinfo` — просмотр данных о текущем пользователе  
- `/user <nickname>` — переключение активного пользователя или сброс  
- `/all_users` — список всех пользователей (только для администратора)  
- `/all_users_sort` — список всех пользователей, отсортированных по `nickname` (только админ)  
- `/help` — вывод справки  

## 🔑 Администратор
- Никнейм администратора задаётся в `.env` файле (переменная `ADMIN_NICKNAME`).
- Для администратора доступны команды `/all_users` и `/all_users_sort`.

## ⚙️ Установка
```bash
git clone https://github.com/your-repo/Go_Djan_ClientBot.git
cd Go_Djan_ClientBot
pip install -r requirements.txt
````

Создайте файл `.env`:

```
BOT_TOKEN=ваш_токен
ADMIN_NICKNAME=adminuser
```

Запустите:

```bash
python manage.py runserver
python bot_main.py
```
## 📸 Скриншоты

Старт: приветствие и справка
![приветствие и справка](docs/screenshots/Start_Help.png)

Успешная регистрация и вывод информации о пользователе
![регистрация и вывод информации](docs/screenshots/Register_myinfo.png)

Список пользователей (порциями по 10)
![Список пользователей](docs/screenshots/all_users.png )

Сортировка пользователей по никнейму (порциями по 10)
![сортировка пользователей](docs/screenshots/all_users_sort.png )




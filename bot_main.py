# bot_main  -- для @Tt_Djn_bot
import telebot
from telebot.types import Message
import requests
import datetime
import os
from dotenv import load_dotenv

API_URL = "http://127.0.0.1:8000/api"

# Загружаем переменные из .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_NICKNAME = os.getenv("ADMIN_NICKNAME")

bot = telebot.TeleBot(BOT_TOKEN)

# Глобальный словарь для хранения текущего nickname по chat_id
user_sessions = {}

S_TEXT = ("\n/register - регистрация нового пользователя, "
          "\nПри этом нужно задать свой Никнейм "
          "\nНикнейм не может начинаться со слэша '/' "
          "\n/myinfo - показать информацию о текущем пользователе, "
          "\n/user <nickname> - для переключения пользователя, "
          "\n/user - выйти из сессии, "
          "\n/all_users - список всех пользователей \n(только для админа), "
          "\n/all_users_sort - список всех пользователей - по Никнейм \n(только для админа). ")

# -----------------------------
# Команда /start
@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, 'Приветствую! '
                          '\nПредставлен набор основных команд, которые требуются '
                          'для регистрации новых пользователей в системе '
                          'и работы со списком пользователей'
                          '\nПодробности в /help ')  # + S_TEXT
    now = datetime.datetime.now().strftime("%d.%m.%Y  %H:%M:%S")
    print("-------------------- /start \nTime_start = " + now)
    print(f" message.chat.id={message.chat.id}" )
    data = {
        "user_id": message.from_user.id,
        "username": message.from_user.username
    }
    print(f"start_command data={data}")

# -----------------------------
# Команда /help
@bot.message_handler(commands=['help'])
def help_meassage(message):
    print("-------------------- /help" )
    s_help = ("ℹ️ Справка:\nКоманды бота: \n/start - начало работы \n/help - справка (этот текст)"
              + S_TEXT)
    bot.reply_to(message, s_help)

# -----------------------------
# Команда /register
@bot.message_handler(commands=['register'])
def register_command(message: Message):
    print("-------------------- /register" )
    chat_id = message.chat.id

    # Шаг 1: запросим у пользователя nickname
    msg = bot.send_message(chat_id, "Введите ваш уникальный Никнейм (nickname):")
    bot.register_next_step_handler(msg, process_register_step)


def process_register_step(message: Message):
    print("-------------------- process_register_step" )
    chat_id = message.chat.id
    nickname = message.text.strip()
    if nickname.startswith("/"):
        print("ERROR /register Bad nick: '/' ")
        bot.send_message(chat_id, "❌ Никнейм не может начинаться со слэша.\nИспользуйте команду /help для справки.")
        return
    if nickname.lower().startswith("admin"):
        print("ERROR /register Bad nick: 'admin' ")
        bot.send_message(chat_id, "❌ Никнейм не может начинаться с 'Admin' или 'admin'. Введите другой:")
        bot.register_next_step_handler(message, process_register_step)
        return

    data = {
        "user_id": message.from_user.id,
        "username": message.from_user.username,
        "nickname": nickname
    }
    print(f"process_register_step date={data} " )

    try:
        print("Запрос api-соединения " +API_URL + "/register/")
        response = requests.post(API_URL + "/register/", json=data)
    except requests.exceptions.ConnectionError:
        print("ERROR /register/ Ошибка соединения с сервером")
        bot.send_message(chat_id, "❌ Ошибка соединения с сервером. Попробуйте позже.")
        return

    if response.status_code == 201:
        print(f"OK! Вы успешно зарегистрированы! Ваш ник: {nickname}")
        user_sessions[chat_id] = nickname
        bot.send_message(chat_id, f"✅ Вы успешно зарегистрированы! Ваш ник: {nickname}")
    elif response.status_code == 200:
        print(f"??️  Вы уже зарегистрированы ранее.")
        user_sessions[chat_id] = nickname
        bot.send_message(chat_id, "ℹ️ Вы уже зарегистрированы ранее.")
    elif response.status_code == 400 and response.json().get("error") == "Nickname already exists, choose another one":
        print(f"400 Такой ник уже существует.")
        bot.send_message(chat_id, "⚠️  Такой ник уже существует. Пожалуйста, выберите другой и введите снова:")
        bot.register_next_step_handler(message, process_register_step)
    else:
        print(f"ERROR Ошибка при регистрации:")
        bot.send_message(chat_id, f"❌ Ошибка при регистрации: {response.text}")

# -----------------------------
# Команда /myinfo
@bot.message_handler(commands=['myinfo'])
def myinfo_command(message: Message):
    print("-------------------- /myinfo" )
    chat_id = message.chat.id
    nickname = user_sessions.get(chat_id)  # Берём nickname из сессии

    if not nickname:
        print("myinfo: Сначала зарегистрируйтесь!")
        bot.send_message(chat_id, "⚠️ Сначала зарегистрируйтесь с помощью /register.")
        return
    if nickname == ADMIN_NICKNAME:
        print("ERROR /myinfo/ Not for Admoin")
        bot.send_message(chat_id, "ℹ️ Администратор не хранится в БД, команда /myinfo для него недоступна.")
        return

    try:
        print("Запрос api " + API_URL + f"/myinfo/{nickname}/")
        response = requests.get(API_URL + f"/myinfo/{nickname}/")
    except requests.exceptions.ConnectionError:
        print("ERROR /myinfo Ошибка соединения с сервером")
        bot.send_message(chat_id, "❌ Ошибка соединения с сервером. Попробуйте позже.")
        return

    if response.status_code == 200:
        data = response.json()
        msg = (
            f"📌 Ваши данные:\n"
            f"Telegram ID: {data['user_id']}\n"
            f"Telegram username: {data['username']}\n"
            f"Никнейм (в системе): {data['nickname']}\n"
            f"Дата регистрации: {data['created_at']}"
        )
        print("OK /myinfo/ ")
        user_sessions[chat_id] = nickname
        bot.send_message(chat_id, msg)
    else:
        print("/myinfo/ Вы ещё не зарегистрированы")
        bot.send_message(chat_id, "⚠️ Пользователь с таким никнеймом не найден. "
                                  "Зарегистрируйтесь заново (/register).")
# end myinfo_command

# -----------------------------
# Команда /user <nickname>
@bot.message_handler(commands=['user'])
def switch_user_command(message: Message):
    print("-------------------- /user" )
    chat_id = message.chat.id
    args = message.text.split(maxsplit=1)

    if len(args) == 1:
        # Ник не указан — сбросить сессию
        print("/user (Ник не указан — сбросить сессию)")
        user_sessions.pop(chat_id, None)
        bot.send_message(chat_id, "🔄 Текущий пользователь сброшен.")
        return

    new_nickname = args[1].strip()
    if new_nickname == ADMIN_NICKNAME:
        print("/user is Admin ")
        user_sessions[chat_id] = ADMIN_NICKNAME
        bot.send_message(chat_id, f"✅ Переключено на администратора")
        return

    try:
        print("Запрос api-соединения " +API_URL + f"/myinfo/{new_nickname}/")
        response = requests.get(API_URL + f"/myinfo/{new_nickname}/")
    except requests.exceptions.ConnectionError:
        print("ERROR /user: Ошибка соединения с сервером ")
        bot.send_message(chat_id, "❌ Ошибка соединения с сервером.")
        return

    if response.status_code == 200:
        print(f"OK /user {new_nickname} ")
        user_sessions[chat_id] = new_nickname
        bot.send_message(chat_id, f"✅ Переключено на пользователя: {new_nickname}")
    else:
        print(f"ERROR /user: Пользователь {new_nickname} не найден")
        bot.send_message(chat_id, f"⚠️ Пользователь {new_nickname} не найден.")
# end switch_user_command

# -----------------------------
# Команда /all_users (только админ)
@bot.message_handler(commands=['all_users'])
def all_users_command(message: Message):
    print("-------------------- /all_users" )
    chat_id = message.chat.id
    nickname = user_sessions.get(chat_id)

    if nickname != ADMIN_NICKNAME:
        print("ERROR нет прав для выполнения!")
        bot.send_message(chat_id, "⛔ У вас нет прав для выполнения этой команды.")
        return

    try:
        print("Запрос api " + API_URL + "/all_users/")
        response = requests.get(API_URL + "/all_users/")
    except requests.exceptions.ConnectionError:
        print("Ошибка соединения с сервером")
        bot.send_message(chat_id, "❌ Ошибка соединения с сервером.")
        return

    if response.status_code == 200:
        print("OK Все пользователи")
        users = response.json()
        if not users:
            bot.send_message(chat_id, "⚠️ Нет зарегистрированных пользователей.")
            return

        # выводим порциями по 10
        for i in range(0, len(users), 10):
            part = users[i:i+10]
            msg = "📋 Пользователи:\n"
            for u in part:
                msg += f"- {u['nickname']} (TG ID: {u['user_id']}, username: {u['username']}, дата: {u['created_at']})\n"
            bot.send_message(chat_id, msg)
    else:
        print("ERROR /all_users: Ошибка соединения с сервером")
        bot.send_message(chat_id, "⚠️ Не удалось получить список пользователей.")
# end all_users_command

@bot.message_handler(commands=['all_users_sort'])
def all_users_sort_command(message: Message):
    print("-------------------- /all_users_sort" )
    chat_id = message.chat.id
    nickname = user_sessions.get(chat_id)

    if nickname != ADMIN_NICKNAME:
        print("ERROR /all_users_sort: нет прав")
        bot.send_message(chat_id, "⛔ У вас нет прав для этой команды.")
        return

    try:
        print("Запрос api " + API_URL + f"/all_users_sort/")
        response = requests.get(API_URL + "/all_users_sort/")
    except requests.exceptions.ConnectionError:
        print("ERROR /all_users_sort: Ошибка соединения с сервером")
        bot.send_message(chat_id, "❌ Ошибка соединения с сервером.")
        return

    if response.status_code == 200:
        print("OK Все пользователи")
        users = response.json()
        if not users:
            bot.send_message(chat_id, "⚠️ Нет зарегистрированных пользователей.")
            return

        # выводим порциями по 10
        for i in range(0, len(users), 10):
            part = users[i:i+10]
            msg = "📋 Пользователи (по никнейму):\n"
            for u in part:
                msg += f"- {u['nickname']} (TG ID: {u['user_id']}, username: {u['username']}, дата: {u['created_at']})\n"
            bot.send_message(chat_id, msg)
    else:
        print("ERROR /all_users_sort: Ошибка соединения с сервером")
        bot.send_message(chat_id, "⚠️ Ошибка при получении списка пользователей.")
# all_users_sort_command


# Команда /test
@bot.message_handler(commands=['test'])
def test_command(message):
    print("-------------------- /test" )
    data = {
        "user_id": message.from_user.id,
        "username": message.from_user.username
    }
    print(f"test: data={data}")
    bot.send_message(message.chat.id,"test OK! end")


# Команда /test_api
@bot.message_handler(commands=['test_api'])
def test_api_command(message):
    print("-------------------- /test_api" )
    print(f"1)  test_api !")
    data = {
        "user_id": message.from_user.id,
        "username": message.from_user.username
    }
    print(f"2)  test_api data={data}")
    # response = requests.post(API_URL + "/test/", json=data)
    s3 = API_URL + "/test/"
    print(f"3)  s3 = {s3}")

    # response = requests.post(API_URL + "/test/")
    response = requests.post(s3)
    print(f"4)  response.status_code = {response.status_code}")
    print(response.text)
    bot.send_message(message.chat.id,"test OK!")


# Команда /films,  /films01
@bot.message_handler(commands=['films'])
@bot.message_handler(commands=['films01'])
def films01_message(message):                                 #  /films01
    print("-------------------- /films" )
    s2 = "<h2>Приложение 'films'</h2>"
    s3 = "<h3>Страница '/films01' - начало просмотра фильмов</h3>"
    print(f"bot films01(message) ===> {s2 + s3}")
    bot.reply_to(message, f'Приветствую! {s2 + s3}')


# -----------------------------
# Запуск бота
if __name__ == "__main__":
    bot.polling(none_stop=True)


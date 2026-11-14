# -*- coding: utf-8 -*-
"""ПітонКоуч 🐍: навчальний Telegram-бот (інформатика, 8 клас, тема «Цикл for»).

 Режими: 📖 Пояснення · 🏋️ Тренування (підказки) · 📝 Тест (контроль знань) · 🏆 Прогрес
Запуск: pip install pyTelegramBotAPI ; вставити токен від @BotFather ; python bot.py
"""
from html import escape
import telebot
from telebot import types

TOKEN = "8946575460:AAFrlz6TKST7H-HlJ8CJdO88c4aoare4RH4"
bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

BTN_EXPLAIN, BTN_TRAIN, BTN_TEST, BTN_PROGRESS = "📖 Пояснення", "🏋️ Тренування", "📝 Тест", "🏆 Прогрес"
LINE = "━━━━━━━━━━━━━━━"


def code(src):
    return f'<pre><code class="language-python">{escape(src)}</code></pre>'


def bar(done, total, size=10):
    filled = round(size * done / total) if total else 0
    return "▰" * filled + "▱" * (size - filled)


EXPLAIN = [
    ("🔁 Навіщо потрібен цикл",
     "Уяви, що треба 5 разів вивести слово «Привіт». Можна написати 5 рядків, але що, якщо їх 1000? "
     "<b>Цикл</b> змушує комп'ютер повторювати дії за нас.\n\n"
     "🎮 Аналогія: у грі персонаж 10 разів б'є ворога. Ти натискаєш кнопку один раз, а гра повторює удар.",
     None),
    ("✍️ Як записати цикл for",
     "Цикл <b>for</b> повторює блок команд задану кількість разів.\n\n"
     "• <code>for</code> — «для кожного»\n• <code>range(3)</code> — скільки повторів\n"
     "• <code>:</code> — обов'язкова двокрапка\n• відступ — команди, що повторюються",
     "for i in range(3):\n    print('Привіт')\n\n# Привіт\n# Привіт\n# Привіт"),
    ("🔢 Що робить range()",
     "<code>range(n)</code> дає числа від <b>0</b> до <b>n−1</b>. Останнє число <b>не входить</b>.\n"
     "<code>range(a, b)</code> починає з <b>a</b> і закінчується на <b>b−1</b>.",
     "for i in range(4):\n    print(i)      # 0 1 2 3\n\nfor i in range(1, 6):\n    print(i)      # 1 2 3 4 5"),
    ("👀 Змінна i",
     "Змінна <code>i</code> щоразу зберігає поточне число. Її можна використовувати в розрахунках.",
     "for i in range(1, 4):\n    print('Квадрат', i, '=', i * i)\n\n# Квадрат 1 = 1\n# Квадрат 2 = 4\n# Квадрат 3 = 9"),
    ("⚠️ Типові помилки",
     "1️⃣ Забули двокрапку після <code>range(...)</code>\n2️⃣ Забули відступ перед командою\n"
     "3️⃣ Думають, що <code>range(5)</code> закінчується на 5 (насправді на 4)",
     "# Правильно\nfor i in range(5):\n    print(i)"),
]

TASKS = [
    {"q": "Скільки разів виконається цикл?", "code": "for i in range(4):\n    print(i)",
     "opts": ["3", "4", "5"], "ok": 1,
     "hints": ["💡 range(n) дає рівно n чисел.", "💡 range(4) дає 0, 1, 2, 3.", "💡 Порахуй числа: 0, 1, 2, 3 — це 4 числа."],
     "why": "range(4) створює числа 0, 1, 2, 3, тобто <b>4 повтори</b>."},
    {"q": "Що виведе програма?", "code": "for i in range(2, 5):\n    print(i)",
     "opts": ["2 3 4", "2 3 4 5", "3 4 5"], "ok": 0,
     "hints": ["💡 Перше число входить, останнє ні.", "💡 Починаємо з 2.", "💡 Закінчуємо на 4, бо 5 не входить."],
     "why": "range(2, 5) починається з 2 і <b>закінчується на 4</b>: 2 3 4."},
    {"q": "Яке число вписати замість ___, щоб вивести 7 зірочок?", "code": "for i in range(___):\n    print('*')",
     "opts": ["6", "7", "8"], "ok": 1,
     "hints": ["💡 Скільки повторів — таке число в range.", "💡 range(n) дає n повторів.", "💡 Потрібно 7 повторів, тож n = 7."],
     "why": "Кількість повторів дорівнює числу в <code>range(7)</code>."},
    {"q": "Знайди помилку в коді:", "code": "for i in range(3)\n    print(i)",
     "opts": ["немає двокрапки", "немає дужок", "зайвий відступ"], "ok": 0,
     "hints": ["💡 Придивись до кінця першого рядка.", "💡 Після заголовка циклу потрібен спеціальний символ.", "💡 Це двокрапка «:»."],
     "why": "Після <code>range(3)</code> обов'язково ставиться <b>двокрапка</b>."},
    {"q": "Що виведе програма?", "code": "for i in range(1, 4):\n    print(i * 2)",
     "opts": ["2 4 6", "1 2 3", "2 4 6 8"], "ok": 0,
     "hints": ["💡 i набуває значень 1, 2, 3.", "💡 Кожне значення множиться на 2.", "💡 1·2, 2·2, 3·2."],
     "why": "i = 1, 2, 3, а <code>i * 2</code> дає <b>2, 4, 6</b>."},
    {"q": "Яка команда створює цикл із відомою кількістю повторів?", "code": None,
     "opts": ["if", "for", "print"], "ok": 1,
     "hints": ["💡 Це слово англійською означає «для».", "💡 Починається з літери f.", "💡 Це for."],
     "why": "<b>for</b> повторює дії задану кількість разів, а if перевіряє умову."},
]

state = {}


def user(uid):
    return state.setdefault(uid, {"xp": 0, "badges": set(), "i": 0, "hints": 0, "mode": None,
                                  "correct": 0, "step": 0, "wrong": [], "best": 0})


def level(xp):
    return "🥉 Новачок" if xp < 40 else "🥈 Практик" if xp < 90 else "🥇 Майстер"


def menu():
    m = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    m.add(BTN_EXPLAIN, BTN_TRAIN, BTN_TEST, BTN_PROGRESS)
    return m


def inline(rows):
    m = types.InlineKeyboardMarkup()
    for row in rows:
        m.row(*[types.InlineKeyboardButton(t, callback_data=d) for t, d in row])
    return m



@bot.message_handler(commands=["start", "help"])
def start(msg):
    user(msg.from_user.id)
    bot.send_message(msg.chat.id,
                     f"🐍 <b>Привіт! Я ПітонКоуч.</b>\n{LINE}\n"
                     "Сьогодні вивчаємо <b>цикл for</b> у Python.\n\n"
                     "📖 <b>Пояснення</b>: коротка тема з прикладами\n"
                     "🏋️ <b>Тренування</b>: вправи з підказками\n"
                     "📝 <b>Тест</b>: перевір свої знання\n"
                     "🏆 <b>Прогрес</b>: бали та бейджі\n\n"
                     "Обери режим кнопкою внизу 👇", reply_markup=menu())


@bot.message_handler(commands=["progress"])
@bot.message_handler(func=lambda m: m.text == BTN_PROGRESS)
def progress(msg):
    u = user(msg.from_user.id)
    badges = "  ".join(f"🏅 {b}" for b in sorted(u["badges"])) or "поки немає, усе попереду!"
    to_next = 40 if u["xp"] < 40 else 90 if u["xp"] < 90 else None
    nxt = f"\nДо наступного рівня: {to_next - u['xp']} XP" if to_next else "\n🎉 Максимальний рівень!"
    bot.send_message(msg.chat.id,
                     f"🏆 <b>Твій прогрес</b>\n{LINE}\n"
                     f"Рівень: {level(u['xp'])}\n⭐ XP: <b>{u['xp']}</b>{nxt}\n"
                     f"📝 Найкращий тест: <b>{u['best']}%</b>\n\n{badges}")


@bot.message_handler(commands=["explain"])
@bot.message_handler(func=lambda m: m.text == BTN_EXPLAIN)
def explain(msg):
    u = user(msg.from_user.id)
    u["step"] = 0
    text, kb = explain_view(u)
    bot.send_message(msg.chat.id, text, reply_markup=kb)


def explain_view(u):
    s, n = u["step"], len(EXPLAIN)
    title, body, example = EXPLAIN[s]
    text = f"<b>{title}</b>\n{bar(s + 1, n)}  крок {s + 1}/{n}\n{LINE}\n{body}"
    if example:
        text += "\n\n" + code(example)
    row = []
    if s > 0:
        row.append(("◀ Назад", "ex:prev"))
    row.append(("Далі ▶", "ex:next") if s < n - 1 else ("🏋️ До тренування", "ex:go"))
    return text, inline([row])


@bot.message_handler(commands=["train", "test"])
@bot.message_handler(func=lambda m: m.text in (BTN_TRAIN, BTN_TEST))
def start_quiz(msg):
    u = user(msg.from_user.id)
    mode = "test" if msg.text in ("/test", BTN_TEST) else "train"
    begin(msg.chat.id, u, mode)


def begin(chat, u, mode):
    u.update(mode=mode, i=0, hints=0, correct=0, wrong=[])
    intro = ("🏋️ <b>Тренування</b>: у тебе є 3 підказки до кожного завдання. Відповідь без підказок дає більше XP!"
             if mode == "train" else
             "📝 <b>Тест</b>: без підказок. Результат і розбір помилок побачиш наприкінці.")
    bot.send_message(chat, intro)
    ask(chat, u)


def ask(chat, u):
    t = TASKS[u["i"]]
    text = f"<b>Питання {u['i'] + 1} з {len(TASKS)}</b>\n{bar(u['i'], len(TASKS))}\n{LINE}\n{t['q']}"
    if t["code"]:
        text += "\n" + code(t["code"])
    kb = inline([[(o, f"ans:{k}")] for k, o in enumerate(t["opts"])])
    bot.send_message(chat, text, reply_markup=kb)


@bot.callback_query_handler(func=lambda c: True)
def on_button(c):
    u = user(c.from_user.id)
    chat, mid = c.message.chat.id, c.message.message_id
    kind, val = c.data.split(":")
    bot.answer_callback_query(c.id)

    if kind == "ex":
        if val == "go":
            bot.edit_message_reply_markup(chat, mid, reply_markup=None)
            return begin(chat, u, "train")
        u["step"] += 1 if val == "next" else -1
        text, kb = explain_view(u)
        return bot.edit_message_text(text, chat, mid, reply_markup=kb)

    if kind == "again":
        bot.edit_message_reply_markup(chat, mid, reply_markup=None)
        return begin(chat, u, val)

    if kind == "review":
        bot.edit_message_reply_markup(chat, mid, reply_markup=None)
        u["step"] = 0
        text, kb = explain_view(u)
        return bot.send_message(chat, text, reply_markup=kb)

    # відповідь на питання
    if u["i"] >= len(TASKS):
        return
    t, choice = TASKS[u["i"]], int(val)
    if choice == t["ok"]:
        bot.edit_message_reply_markup(chat, mid, reply_markup=None)
        u["correct"] += 1
        gain = 10 if (u["mode"] == "test" or u["hints"] == 0) else 5
        u["xp"] += gain
        if u["mode"] == "train" and u["hints"] == 0:
            u["badges"].add("Без підказок")
        bot.send_message(chat, f"✅ <b>Правильно!</b> +{gain} XP\n{t['why']}")
        return next_question(chat, u)

    if u["mode"] == "train":
        h = min(u["hints"], 2)
        u["hints"] += 1
        bot.send_message(chat, f"❌ Ще не те, але ти близько!\n{t['hints'][h]}\n<i>Підказка {h + 1} з 3. Спробуй ще раз 👆</i>")
        return
    bot.edit_message_reply_markup(chat, mid, reply_markup=None)
    u["wrong"].append((u["i"], choice))
    bot.send_message(chat, "📌 Відповідь записано.")
    next_question(chat, u)


def next_question(chat, u):
    u["i"] += 1
    u["hints"] = 0
    ask(chat, u) if u["i"] < len(TASKS) else finish(chat, u)


def finish(chat, u):
    n = len(TASKS)
    pct = 100 * u["correct"] // n
    u["best"] = max(u["best"], pct) if u["mode"] == "test" else u["best"]
    u["badges"].add("Перший цикл")
    if u["correct"] == n:
        u["badges"].add("Ідеальний результат")
    medal, tip = (("🏆", "Чудово! Ти готовий до циклів з умовою.") if pct >= 80 else
                  ("👍", "Непогано! Повтори теорію й спробуй ще раз.") if pct >= 60 else
                  ("🌱", "Не засмучуйся, це нормально. Почни з пояснення, а потім потренуйся."))
    text = (f"{medal} <b>Результат</b>\n{LINE}\n{bar(u['correct'], n)}  <b>{u['correct']}/{n}</b> ({pct}%)\n\n"
            f"{tip}\n⭐ XP: {u['xp']}   {level(u['xp'])}")
    if u["mode"] == "test" and u["wrong"]:
        text += f"\n\n🔎 <b>Розбір помилок</b>"
        for qi, ch in u["wrong"]:
            t = TASKS[qi]
            text += f"\n\n<b>{qi + 1}.</b> {t['q']}\nТвоя відповідь: {escape(t['opts'][ch])}\nПравильно: <b>{escape(t['opts'][t['ok']])}</b>\n{t['why']}"
    kb = inline([[("🔁 Ще раз", f"again:{u['mode']}"), ("📖 Повторити тему", "review:x")]])
    bot.send_message(chat, text, reply_markup=kb)


if __name__ == "__main__":
    print("ПітонКоуч запущено")
    bot.infinity_polling()

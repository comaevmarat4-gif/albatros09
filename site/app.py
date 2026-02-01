from flask import Flask, render_template, request, redirect, url_for
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

# ===== НАСТРОЙКИ ПОЧТЫ =====
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "albatroskchr@gmail.com"
SENDER_PASSWORD = "ТУТ_ПАРОЛЬ_ПРИЛОЖЕНИЯ_GMAIL"

DIRECTOR_EMAIL = "med_albatros@mail.ru"
# ===========================


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/send", methods=["POST"])
def send():
    name = request.form.get("name")
    phone = request.form.get("phone")
    message_text = request.form.get("message")

    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = DIRECTOR_EMAIL
    msg["Subject"] = "Письмо директору — сайт Альбатрос"

    msg.set_content(f"""
Новое сообщение с сайта

Имя: {name}
Телефон: {phone}

Сообщение:
{message_text}
""")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
            print("Письмо отправлено")
    except Exception as e:
        print("Ошибка отправки:", e)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
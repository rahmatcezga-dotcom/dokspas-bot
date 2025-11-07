from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("8503697757:AAHJirZxiiE3-M0AnwOZ7uUDz4IcmohvtvY")
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

WELCOME_TEXT = """
🛡️ **ДокСпас — документы, Онлайн**

🔍 [Пробник — 150 ₽](https://send.tinkoff.ru/xxx)
📝 [Быстрый документ — 500 ₽](https://send.tinkoff.ru/yyy)
🛡️ [Усиленный — 1500 ₽](https://send.tinkoff.ru/zzz)

💬 После оплаты пришлите ОДНИМ СООБЩЕНИЕМ:

ФИО:
Контакт:
Суть проблемы:
Цель:
Согласен на обработку персональных данных (ФЗ-152).

"""

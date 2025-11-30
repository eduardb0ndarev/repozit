from flask import Flask, render_template, request, jsonify, send_file
import os
import json

app = Flask(__name__)

# Загружаем главы из JSON файла
def load_chapters():
    try:
        with open('data/chapters.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Файл chapters.json не найден")
        return {}
    except json.JSONDecodeError as e:
        print(f"Ошибка в формате JSON: {e}")
        return {}

CHAPTERS = load_chapters()

@app.route('/')
def index():
    return render_template('index.html', chapters=CHAPTERS)

@app.route('/chapter/<chapter_id>')
def get_chapter(chapter_id):
    chapter = CHAPTERS.get(chapter_id, {})
    return jsonify(chapter)

@app.route('/chat/<mode>')
def chat_mode(mode):
    return render_template(f'chat_{mode}.html', mode=mode)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

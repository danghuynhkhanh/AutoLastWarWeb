from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

SETTINGS_FILE = 'settings.json'

def load_settings():
    with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_settings(data):
    with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    data = load_settings()
    return render_template('index.html',
                           video_url=data['video_url'],
                           instructions=data['instructions'],
                           contact=data['contact'])

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    data = load_settings()
    if request.method == 'POST':
        data['video_url'] = request.form['video_url']
        data['instructions'] = request.form['instructions']
        data['contact'] = request.form['contact']
        save_settings(data)
        return redirect('/admin')
    return render_template('admin.html',
                           video_url=data['video_url'],
                           instructions=data['instructions'],
                           contact=data['contact'])

if __name__ == '__main__':
    app.run(debug=True)

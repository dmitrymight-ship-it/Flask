from flask import Flask
import random

app = Flask(__name__)

facts_list = ["127868", "964589", '463473', '757475', '005678', '395634', '294719', '564438', '016437']

@app.route("/secret")
def hello_world():
    return f'<h1>Ваш сгенерированный пароль:{random.choice(facts_list)}</h1>'


@app.route("/start")
def start_world():
    return '<h1>Приветики</h1>'

app.run(debug=True)
from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Средний пользователь проверяет свой телефон около 150 раз в день.",
    "Номофобия — это страх остаться без мобильного телефона.",
    "Постоянное использование гаджетов перед сном снижает выработку мелатонина.",
    "Около 23% людей испытывают фантомные вибрации."
]

@app.route("/")
def hello_world():
    return f'<h1>Hello, World!</h1><a href="/test">Тестовая страница</a><p><a href="/coin">Бросить монетку</a><p>{random.choice(facts_list)}</p>'

@app.route("/test")
def test():
    return '<h1>Тестовая страница</h1><a href="/">Другая страница</a>'

@app.route("/coin")
def coin_flip():
    result = random.choice(["Орёл", "Решка"])
    return f'''<h1>Результат броска: {result}</h1><a href="/">Вернуться на главную</a> | <a href="/coin">Бросить ещё раз</a>'''


app.run(debug=True)

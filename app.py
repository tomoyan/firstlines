from flask import Flask, render_template, request, jsonify
import random
import datetime

app = Flask(__name__)

@app.context_processor
def inject_now():
    return {"now": datetime.datetime.now()}

COMPLIMENTS = [
    "You have the energy of a double espresso on a Monday morning ☕",
    "Your curiosity could power a small city 🔋",
    "You're the kind of person who reads documentation voluntarily 📖",
    "You clearly have exceptional taste in web apps ✨",
    "You're basically a human debugging machine 🐛",
    "The universe conspired to make you exactly this awesome 🌌",
    "You're the semicolon in a world of syntax errors 💻",
    "Your vibe is immaculate and your code probably is too 🚀",
]

FACTS = [
    "Honey never spoils — archaeologists found 3000-year-old honey in Egyptian tombs.",
    "A group of flamingos is called a 'flamboyance'. Obviously.",
    "Bananas are technically berries, but strawberries are not.",
    "The dot over the letter 'i' is called a tittle.",
    "Oxford University is older than the Aztec Empire.",
    "Cleopatra lived closer in time to the Moon landing than to the pyramids being built.",
    "The shortest war in history lasted 38–45 minutes (Anglo-Zanzibar War, 1896).",
    "There are more possible chess games than atoms in the observable universe.",
]

QUOTES = [
    {"text": "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", "author": "Martin Fowler"},
    {"text": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
    {"text": "Experience is the name everyone gives to their mistakes.", "author": "Oscar Wilde"},
    {"text": "In order to be irreplaceable, one must always be different.", "author": "Coco Chanel"},
    {"text": "Java is to JavaScript what car is to carpet.", "author": "Chris Heilmann"},
    {"text": "The best error message is the one that never shows up.", "author": "Thomas Fuchs"},
]

@app.route("/")
def home():
    greeting = get_greeting()
    quote = random.choice(QUOTES)
    return render_template("home.html", greeting=greeting, quote=quote)

@app.route("/playground", methods=["GET", "POST"])
def playground():
    result = None
    mode = request.form.get("mode", "")
    user_input = request.form.get("user_input", "")

    if request.method == "POST":
        if mode == "reverse":
            result = user_input[::-1]
        elif mode == "shout":
            result = user_input.upper() + "!!!"
        elif mode == "whisper":
            result = user_input.lower() + "..."
        elif mode == "compliment":
            result = random.choice(COMPLIMENTS)
        elif mode == "fact":
            result = random.choice(FACTS)
        elif mode == "count":
            result = f"Your text has {len(user_input)} characters, {len(user_input.split())} words, and {user_input.count(' ') + 1 if user_input.strip() else 0} spaces."
        elif mode == "leet":
            leet_map = {'a':'4','e':'3','i':'1','o':'0','s':'5','t':'7'}
            result = ''.join(leet_map.get(c.lower(), c) for c in user_input)

    return render_template("playground.html", result=result, mode=mode, user_input=user_input)

@app.route("/about")
def about():
    skills = [
        {"name": "Python", "level": 90},
        {"name": "Flask / FastAPI", "level": 85},
        {"name": "JavaScript", "level": 80},
        {"name": "React", "level": 75},
        {"name": "SQL & Databases", "level": 78},
        {"name": "Docker & DevOps", "level": 70},
        {"name": "Machine Learning", "level": 65},
        {"name": "UI / UX Design", "level": 60},
    ]
    timeline = [
        {"year": "2018", "event": "Wrote first 'Hello, World!' — didn't sleep for a week from excitement"},
        {"year": "2019", "event": "Built my first full-stack app. It was held together with duct tape and hope"},
        {"year": "2021", "event": "Fell down the rabbit hole of open-source contributions"},
        {"year": "2022", "event": "Started freelancing — survived on coffee and Stack Overflow"},
        {"year": "2023", "event": "Joined a startup as lead developer. Chaos never felt so good"},
        {"year": "2025", "event": "Building cool things and having a great time doing it"},
    ]
    return render_template("about.html", skills=skills, timeline=timeline)

@app.route("/api/quote")
def api_quote():
    return jsonify(random.choice(QUOTES))

def get_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"

if __name__ == "__main__":
    app.run(debug=True)

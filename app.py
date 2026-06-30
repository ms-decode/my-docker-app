from flask import Flask, render_template_string
import datetime
import random

app = Flask(__name__)

# Visitor counter
visitor_count = 0

# Fun facts list
fun_facts = [
    "🐱 Cats sleep 70% of their lives!",
    "🐶 Dogs dream just like humans!",
    "🦋 Butterflies taste with their feet!",
    "🐧 Penguins propose with a pebble!",
    "🦄 The unicorn is Scotland's national animal!",
    "🐳 A blue whale's heart weighs 400 pounds!",
    "🐘 Elephants can't jump!",
    "🦒 Giraffes have blue tongues!",
    "🐝 Bees have five eyes!",
    "🦉 Owls can't move their eyes!"
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>My Docker App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 50px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            min-height: 100vh;
        }
        .container {
            background: rgba(255,255,255,0.1);
            border-radius: 20px;
            padding: 40px;
            max-width: 600px;
            margin: 0 auto;
            backdrop-filter: blur(10px);
            transition: 0.5s;
        }
        h1 {
            font-size: 3em;
            margin-bottom: 10px;
        }
        .time {
            font-size: 1.5em;
            margin: 20px 0;
        }
        .docker-icon {
            font-size: 5em;
            margin: 20px 0;
        }
        .info {
            background: rgba(255,255,255,0.2);
            padding: 15px;
            border-radius: 10px;
            margin-top: 20px;
        }
        .info a {
            color: white;
            text-decoration: underline;
        }
        .button {
            background: rgba(255,255,255,0.2);
            border: 2px solid white;
            color: white;
            padding: 12px 24px;
            font-size: 1.2em;
            border-radius: 25px;
            cursor: pointer;
            margin: 10px;
            transition: 0.3s;
        }
        .button:hover {
            background: rgba(255,255,255,0.4);
            transform: scale(1.05);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="docker-icon">🐳</div>
        <h1>Hello from Docker!</h1>
        <p>Welcome, <strong>{{ name }}</strong>! 🎉</p>
        <p>Your containerized app is running successfully!</p>
        <div class="time">
            <strong>Server Time:</strong> {{ current_time }}
        </div>
        <div class="time">
            👀 <strong>Visitors:</strong> {{ visits }} people have visited!
        </div>
        <button class="button" onclick="changeColor()">🎨 Click for Surprise Color!</button>
        <div class="info">
            <p><strong>Container Info:</strong></p>
            <p>✅ Running inside Docker container</p>
            <p>✅ Flask Web Framework</p>
            <p>✅ Python 3.9</p>
            <p>🔗 <a href="/fact">Click for a Fun Fact!</a></p>
        </div>
    </div>
    <script>
    function changeColor() {
        const colors = ['#ff6b6b', '#ffd93d', '#6bcb77', '#4d96ff', '#ff6bff', '#ff9f43', '#ff4757', '#2ed573'];
        const randomColor = colors[Math.floor(Math.random() * colors.length)];
        document.querySelector('.container').style.background = randomColor;
        document.querySelector('.container').style.boxShadow = '0 10px 40px rgba(0,0,0,0.3)';
    }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    global visitor_count
    visitor_count += 1
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(HTML_TEMPLATE, current_time=current_time, visits=visitor_count, name="MARYAM SHEHZADI")

@app.route('/fact')
def fact():
    random_fact = random.choice(fun_facts)
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Fun Fact!</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px;
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                color: white;
                min-height: 100vh;
            }
            .container {
                background: rgba(255,255,255,0.15);
                border-radius: 20px;
                padding: 40px;
                max-width: 500px;
                margin: 0 auto;
                backdrop-filter: blur(10px);
            }
            .fact-emoji {
                font-size: 5em;
                margin: 20px 0;
            }
            .fact-text {
                font-size: 1.8em;
                margin: 20px 0;
            }
            .button {
                background: white;
                border: none;
                color: #f5576c;
                padding: 12px 30px;
                font-size: 1.2em;
                border-radius: 25px;
                cursor: pointer;
                margin: 10px;
                font-weight: bold;
            }
            .button:hover {
                transform: scale(1.05);
            }
            .back {
                color: white;
                text-decoration: none;
                font-size: 1.2em;
                display: inline-block;
                margin-top: 20px;
            }
            .back:hover {
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="fact-emoji">{{ fact.split()[0] }}</div>
            <div class="fact-text">{{ fact }}</div>
            <button class="button" onclick="location.reload()">✨ New Fact</button>
            <br>
            <a href="/" class="back">🏠 Back to Home</a>
        </div>
    </body>
    </html>
    """, fact=random_fact)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
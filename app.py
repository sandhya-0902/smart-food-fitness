from flask import Flask, render_template, request, redirect
import sqlite3
from textblob import TextBlob
import pickle

app = Flask(__name__)

# ------------------- Load ML Model -------------------
# Load the trained Decision Tree model and encoders (created by train_model.py)
diet_model = pickle.load(open("diet_model.pkl", "rb"))
diet_encoders = pickle.load(open("diet_encoders.pkl", "rb"))

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    # Drop existing table to cleanly add the new weight column (wipes test data)
    c.execute('DROP TABLE IF EXISTS records')
    c.execute('''CREATE TABLE records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    age INTEGER,
                    weight REAL,
                    goal TEXT,
                    mood TEXT,
                    waste TEXT,
                    diet TEXT,
                    mental TEXT,
                    waste_tip TEXT
                )''')
    conn.commit()
    conn.close()

# ------------------- Recommendation Logic -------------------

def get_age_group(age):
    """Convert numeric age to age group category for the ML model."""
    age = int(age)
    if age < 30:
        return "young"
    elif age < 55:
        return "adult"
    else:
        return "senior"

def diet_recommender(age, goal, activity, diet_pref):
    """Uses a trained ML Decision Tree model to predict diet recommendation."""
    try:
        age_group = get_age_group(age)
        input_data = [[
            diet_encoders["age_group"].transform([age_group])[0],
            diet_encoders["goal"].transform([goal])[0],
            diet_encoders["activity_level"].transform([activity])[0],
            diet_encoders["diet_pref"].transform([diet_pref])[0],
        ]]
        prediction = diet_model.predict(input_data)
        return prediction[0]
    except Exception as e:
        return "Sorry, couldn't generate a recommendation. Please try different inputs."

def mental_health_tips(user_text):
    """Uses NLP sentiment analysis to detect mood from free text."""
    blob = TextBlob(user_text)
    polarity = blob.sentiment.polarity  # Range: -1.0 (negative) to +1.0 (positive)
    if polarity < -0.3:
        mood = "very stressed"
        tip = "You seem really stressed. Try deep breathing exercises, take a warm bath, and consider talking to a counselor."
    elif polarity < 0:
        mood = "slightly anxious"
        tip = "You seem a bit anxious. Go for a short walk, drink water, and listen to calming music."
    elif polarity < 0.3:
        mood = "neutral"
        tip = "You seem okay. Maintain your routine with hobbies, light exercise, and good sleep."
    else:
        mood = "happy"
        tip = "You're feeling great! Keep it up with positivity, gratitude journaling, and helping others."
    return mood, tip

def waste_sorting(item):
    if item in ["fruit_peel", "veg_scrap"]:
        return "🌱 Organic Waste: Composting this reduces landfill methane emissions and creates nutrient-rich soil for plants!"
    elif item in ["plastic_bottle", "wrapper"]:
        return "♻️ Recyclable Plastic: Rinse and place in the dry waste bin. Recycling one plastic bottle saves enough energy to power a lightbulb for 4 hours."
    elif item in ["paper", "cardboard"]:
        return "📄 Paper Waste: Keep it dry and recycle it. Recycling paper saves trees and significantly reduces water usage in production."
    else:
        return "🗑️ General Waste: Dispose of this responsibly. Try to reduce usage of non-recyclable materials to lower your environmental footprint."

# ------------------- Routes -------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    name = request.form.get("name")
    age = request.form.get("age")
    weight = request.form.get("weight")
    goal = request.form.get("goal")
    activity = request.form.get("activity")
    diet_pref = request.form.get("diet_pref")
    mood_text = request.form.get("mood")
    waste = request.form.get("waste")

    try:
        weight = float(weight)
    except (ValueError, TypeError):
        weight = 0.0

    # ML-based diet recommendation (uses trained Decision Tree model)
    diet = diet_recommender(age, goal, activity, diet_pref)

    # NLP-based mental health tip (uses TextBlob sentiment analysis)
    detected_mood, mental = mental_health_tips(mood_text)

    # Rule-based waste sorting
    waste_tip = waste_sorting(waste)

    # DB Operations & Weight History Logic
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    # Fetch previous weight
    c.execute("SELECT weight FROM records WHERE name = ? ORDER BY id DESC LIMIT 1", (name,))
    prev_record = c.fetchone()
    
    weight_message = ""
    if prev_record and prev_record[0]:
        prev_weight = prev_record[0]
        diff = round(weight - prev_weight, 2)
        if diff > 0:
            weight_message = f"Welcome back, {name}! You have gained {diff} kg since your last entry."
        elif diff < 0:
            weight_message = f"Welcome back, {name}! Great job, you have lost {abs(diff)} kg since your last entry."
        else:
            weight_message = f"Welcome back, {name}! Your weight has remained exactly the same ({weight} kg)."
    else:
        weight_message = f"Welcome, {name}! This is your first entry. Your starting weight is {weight} kg."

    # Save new record
    c.execute("INSERT INTO records (name, age, weight, goal, mood, waste, diet, mental, waste_tip) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
              (name, age, weight, goal, detected_mood, waste, diet, mental, waste_tip))
    conn.commit()
    conn.close()

    return render_template("result.html", name=name, age=age, weight_message=weight_message, diet=diet, mental=mental, waste=waste_tip, mood=detected_mood)

@app.route("/records")
def records():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT name, age, weight, goal, mood, waste, diet, mental, waste_tip FROM records")
    rows = c.fetchall()
    conn.close()
    return render_template("records.html", rows=rows)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
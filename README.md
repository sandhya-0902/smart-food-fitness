# 🥗 Smart Food & Fitness Companion

A comprehensive web application that provides personalized recommendations for **Healthy Eating**, **Mental Wellness**, and **Eco-Friendly Living**.

## 🚀 Features

- **🥑 AI-Powered Diet Recommender**: Uses a **Machine Learning (Decision Tree)** model trained on user data to provide personalized diet tips based on age, goals, activity level, and dietary preferences.
- **🧘 NLP-Powered Mental Health Advisor**: Uses **Natural Language Processing (Sentiment Analysis)** via TextBlob to understand how you feel and provide relevant wellness tips.
- **♻️ Waste Sorting Advisor**: A rule-based system to guide you on how to dispose of common household waste responsibly.
- **💾 History Tracking**: Saves all your recommendations in an **SQLite** database so you can view your progress over time.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: Scikit-learn (Decision Tree Classifier)
- **NLP**: TextBlob
- **Database**: SQLite
- **Frontend**: HTML5, CSS3 (Jinja2 Templating)

## 📋 How to Run

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/smart_food_fitness.git
   cd smart_food_fitness
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the ML Model**:
   Run this once to generate the prediction model:
   ```bash
   python train_model.py
   ```

4. **Start the Application**:
   ```bash
   python app.py
   ```
   Open your browser and visit `http://127.0.0.1:5000`.

## 📂 Project Structure

- `app.py`: The main Flask application and routing logic.
- `train_model.py`: Script to train the Machine Learning model.
- `diet_data.csv`: Dataset used for training the diet recommender.
- `database.db`: SQLite database for storing user records.
- `templates/`: HTML files for the web interface.
- `static/`: CSS styling for the application.

---
Made with ❤️ by [Your Name]

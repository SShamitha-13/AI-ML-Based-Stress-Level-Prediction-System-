from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open('stress_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/form')
def form():
    return render_template('predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        values = [int(v) for v in request.form.values() if v.strip() != ""]

        total_score = sum(values)

        # ------------------ LOGIC ------------------

        if total_score <= 15:
            result = "Low Stress"
            score = 30
            advice = {
                "level": "low",
                "message": "You're doing well 👍 Maintain a healthy lifestyle.",
                "tips": [
                    "Drink enough water (at least 2-3L daily)",
                    "Sleep at least 5-7 hours",
                    "Maintain a proper routine"
                ],
                "show_precautions": False
            }

        elif total_score <= 25:
            result = "Medium Stress"
            score = 65
            advice = {
                "level": "medium",
                "message": "Moderate stress detected. Take care before it increases.",
                "tips": [
                    "Practice deep breathing daily",
                    "Take breaks while studying/working",
                    "Avoid overthinking and screen overload"
                ],
                "precautions": [
                    "Light exercise or walking",
                    "Meditation (10 mins)",
                    "Listen to music / relax"
                ],
                "doctor": "You may consult a doctor if needed.",
                "show_precautions": True
            }

        elif total_score <= 45:
            result = "High Stress"
            score = 80
            advice = {
                "level": "high",
                "message": "High stress detected ⚠️ Take precautions immediately.",
                "tips": [
                    "4-7-8 breathing technique",
                    "Daily meditation (15 mins)",
                    "Avoid caffeine & junk food"
                ],
                "precautions": [
                    "Avoid isolation"
                    "Yoga / breathing exercises",
                    "Eat fruits, nuts, healthy food",
                    "Proper sleep routine"
                ],
                "doctor": "⚠️ It is recommended to consult a doctor.",
                "show_precautions": True
            }

        else:
            result = "Very High Stress"
            score = 95
            advice = {
                "level": "very_high",
                "message": "Very High Stress 🚨 Immediate medical attention required.",
                "tips": [
                    "Do not ignore symptoms",
                    "Stay with family/friends",
                    "Avoid isolation"
                ],
                "doctor": "🚨 Please visit a hospital immediately.",
                "show_precautions": False
            }

        # ------------------------------------------------

        return render_template(
            'result.html',
            prediction=result,
            score=score,
            advice=advice,
            values=request.form
        )

    except Exception as e:
        return f"Error occurred: {str(e)}"


if __name__ == "__main__":
    app.run(debug=True)
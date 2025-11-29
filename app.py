from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

cars = pd.DataFrame({
    "CarType": ["i10", "Swift", "Baleno", "Creta"],
    "Price": [6, 7, 8, 12],
    "Mileage": [20, 22, 21, 16],
    "Maintenance": ["Low", "Medium", "Medium", "High"],
    "Size": ["Small", "Small", "Medium", "Large"]
})

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/recommend', methods=['POST'])
def recommend():
    budget = float(request.form['budget'])
    driving = int(request.form['driving'])
    pref = request.form['maintenance']
    family = request.form['family']

    filtered = cars[cars["Price"] <= budget]
    recommendations = []

    for _, row in filtered.iterrows():
        score = 0
        
        if driving > 1000 and row["Mileage"] >= 20:
            score += 2
        
        if pref == "yes" and row["Maintenance"] == "Low":
            score += 2
        
        if family == "yes" and row["Size"] in ["Medium", "Large"]:
            score += 2
        
        score += max(0, 3 - abs(budget - row["Price"]))
        
        recommendations.append((row["CarType"], score))

    recommendations = sorted(recommendations, key=lambda x: x[1], reverse=True)

    if recommendations:
        best_car = recommendations[0][0]
        return render_template("result.html", best=best_car, all=recommendations)
    else:
        return render_template("result.html", best=None, all=None)

if __name__ == '__main__':
    app.run(debug=True)

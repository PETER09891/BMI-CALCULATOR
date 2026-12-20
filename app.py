from flask import Flask, render_template, request

app = Flask(__name__)


def classify_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    return "Obese"


@app.route("/", methods=["GET", "POST"])
def index():
    bmi = None
    category = None
    error = None

    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height_cm = float(request.form["height"])
            if weight <= 0 or height_cm <= 0:
                error = "Weight and height must be greater than zero."
            else:
                height_m = height_cm / 100.0
                bmi = round(weight / (height_m ** 2), 2)
                category = classify_bmi(bmi)
        except (ValueError, KeyError):
            error = "Please enter valid numeric values for weight and height."

    return render_template("index.html", bmi=bmi, category=category, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("iris_model.joblib")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            values = [
                float(request.form["sepal_length"]),
                float(request.form["sepal_width"]),
                float(request.form["petal_length"]),
                float(request.form["petal_width"])
            ]

            if any(value <= 0 for value in values):
                raise ValueError("Measurements must be greater than zero.")

            result = int(model.predict([values])[0])

            species = {
                0: "Iris Setosa",
                1: "Iris Versicolor",
                2: "Iris Virginica"
            }

            prediction = species.get(result, str(result))

        except ValueError as e:
            error = str(e) or "Please enter valid numeric values."
        except (KeyError, TypeError):
            error = "Please enter all four measurements."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

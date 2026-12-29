# AI-Lab-12-Flask-Iris-Prediction
Lab 12 – Flask Web Application for Iris Species Prediction using a trained Decision Tree model.
# AI Lab 12 – Flask Web Application for Iris Species Prediction

## Overview
This practical demonstrates how to deploy a trained Machine Learning model through a simple Flask web application. The Decision Tree model developed in Lab 11 is reused to predict Iris flower species.

## Dataset
- **Name:** Iris Species Dataset
- **Source:** [Kaggle – Iris Dataset](https://www.kaggle.com/datasets/uciml/iris)
- **Target Column:** Species
- **Input Features:** Sepal Length, Sepal Width, Petal Length, Petal Width

## Tools & Technologies
- Python
- Flask
- Scikit-learn
- Joblib
- HTML and CSS
- GitHub

## Application Features
1. Accepts four flower measurements through an HTML form.
2. Loads the previously trained Decision Tree model.
3. Predicts the Iris flower species.
4. Displays the prediction on the web page.
5. Validates user input and displays helpful error messages.

## Model Information
- **Algorithm:** Decision Tree Classifier
- **Learning Type:** Supervised Learning
- **Problem Type:** Multiclass Classification
- **Model File:** `iris_model.joblib`

## Project Structure
- `app.py` – Flask backend.
- `templates/index.html` – Web application interface.
- `requirements.txt` – Required Python libraries.
- `iris_model.joblib` – Trained model from Lab 11.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Testing
The application should be tested with:
- Two valid flower measurement examples.
- One invalid input example.

## Important Note
The application uses the saved model from Lab 11. It does not train a new model for each prediction. Predictions are model estimates, not guaranteed results.

## Author
Artificial Intelligence Lab – Lab 12

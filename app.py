from flask import Flask, render_template, request
from forms import ChurnForm
import joblib
from preprocessing import preprocess_input  # your custom function

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'

# Load models
ann_model = joblib.load("ann_model.joblib")
lr_model = joblib.load("logistic_model.joblib")
xgb_model = joblib.load("xgb_model.joblib")

def interpret(pred, model_name):
    return f"Customer will <b>{'leave' if pred == 1 else 'stay'}</b> (according to {model_name})"

@app.route("/", methods=["GET"])
def home():
    return render_template("home.html")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    form = ChurnForm()

    if request.method == "POST" and form.validate_on_submit():
        input_data = {
            'CreditScore': form.CreditScore.data,
            'Geography': form.Geography.data,
            'Gender': form.Gender.data,
            'Age': form.Age.data,
            'Tenure': form.Tenure.data,
            'Balance': form.Balance.data,
            'NumOfProducts': form.NumOfProducts.data,
            'HasCrCard': form.HasCrCard.data,
            'IsActiveMember': form.IsActiveMember.data,
            'EstimatedSalary': form.EstimatedSalary.data
        }

        processed_input = preprocess_input(input_data)

        prediction_ann = ann_model.predict(processed_input)[0]
        prediction_lr = lr_model.predict(processed_input)[0]
        prediction_xgb = xgb_model.predict(processed_input)[0]

        message = (
            f"{interpret(prediction_ann, 'ANN Model')}<br>"
            f"{interpret(prediction_lr, 'Logistic Regression Model')}<br>"
            f"{interpret(prediction_xgb, 'XGBoost Model')}"
        )
    else:
        message = None

    return render_template("predict.html", title="Predict", form=form, output=message)

if __name__ == "__main__":
    app.run(debug=True)

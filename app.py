from flask import Flask, request, render_template
import pandas as pd
import pickle

app = Flask(__name__)

def get_cleaned_data(form_data):
    gestation = form_data["gestation"]
    parity = form_data["parity"]
    age = form_data["age"]
    height = form_data["height"]
    weight = form_data["weight"]
    smoke = form_data["smoke"]

    cleaned_baby_data = {
        "gestation" : [float(gestation)],
        "parity" : [int(parity)],
        "age" : [float(age)],
        "height" : [float(height)],
        "weight" : [float(weight)],
        "smoke" : [float(smoke)]
    }

    return cleaned_baby_data

@app.route("/", methods = ["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def get_predictions():
    # get data from user
    baby_data_form = request.form

    baby_data = get_cleaned_data(baby_data_form)

    # convert data into DataFrame
    baby_df = pd.DataFrame(baby_data)

    # Load trained model
    with open("model.pkl", "rb") as obj:
        model = pickle.load(obj)

    # Make prediction on user data
    prediction = model.predict(baby_df)
    prediction = round(float(prediction), 2)

    # return response
    response = { "prediction" : prediction }
    return render_template("index.html",response = response)

if __name__ == "__main__":
    app.run(debug=True)
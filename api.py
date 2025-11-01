from flask import Flask, request, jsonify, render_template
import pandas as pd
import pickle

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def get_predictions():
    # get data from user
    baby_data = request.get_json()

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
    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)
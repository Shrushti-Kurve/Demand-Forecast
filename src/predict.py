import pickle

model = pickle.load(open("models/forecast.pkl", "rb"))

def inventory_decision(pred):
    if pred > 8000:
        return "Increase stock"
    elif pred < 3000:
        return "Reduce stock"
    else:
        return "Maintain stock"

def predict(data):
    X = [[
        data["lag_1"],
        data["lag_2"],
        data["lag_3"],
        data["day"],
        data["month"]
    ]]

    pred = model.predict(X)[0]

    return {
        "predicted_sales": float(pred),
        "decision": inventory_decision(pred)
    }
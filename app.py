from flask import Flask,render_template,request
import pickle
import numpy as np

app=Flask(__name__)

model=pickle.load(open("model.pkl","rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])
def predict():

    cgpa=float(request.form["cgpa"])
    iq=float(request.form["iq"])

    result=model.predict(np.array([[cgpa,iq]]))[0]

    prediction="YES ✅" if result==1 else "NO ❌"

    return render_template(
        "index.html",
        prediction=prediction
    )

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
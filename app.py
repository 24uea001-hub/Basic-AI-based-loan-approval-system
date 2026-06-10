from flask import Flask, render_template, request, redirect,url_for
import joblib
app=Flask(__name__)
users=[] 

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/predict', methods=['POST'])

def predict():
    print("predict button clicked")
    print("request.form")
    name=request.form.get('name')
    age = int(request.form['age'])
    income = int(request.form['income'])
    loan = int(request.form['loan'])
    credit = int(request.form['credit'])

    prediction = model.predict([[age, income, loan, credit]])

    if prediction[0] == 1:
        result = "Loan Approved"
    else:
        result = "Loan Rejected"
    print("Result=",result)

    if credit >= 750:
     risk = "Low Risk"
    elif credit >= 600:
     risk = "Medium Risk"
    else:
     risk = "High Risk"

    users.append({
      "name": name,
      "age": age,
      "income": income,
      "loan": loan,
      "credit": credit,
      "result": result,
      "risk": risk
  })
    return render_template(
    "index.html",
    result=result,
    risk=risk,
    name=name,
    age=age,
    income=income,
    loan=loan,
    credit=credit
)
@app.route('/dashboard')
def dashboard():

    total = len(users)
    approved = len([u for u in users if u["result"] == "Loan Approved"])
    rejected = total - approved

    return render_template(
        "dashboard.html",
        total=total,
        approved=approved,
        rejected=rejected,
        users=users
    )

if __name__ == '__main__':
    app.run(debug=True)
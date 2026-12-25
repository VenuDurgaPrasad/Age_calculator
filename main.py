
from flask import Flask, render_template, request
from datetime import date

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    age = None

    if request.method == "POST":
        dob = request.form.get("dob")

        if dob:
            birth_date = date.fromisoformat(dob)
            today = date.today()

            years = today.year - birth_date.year
            months = today.month - birth_date.month
            days = today.day - birth_date.day

            if days < 0:
                months -= 1
                previous_month = today.month - 1 or 12
                previous_year = today.year if today.month > 1 else today.year - 1
                from calendar import monthrange
                days += monthrange(previous_year, previous_month)[1]

            if months < 0:
                years -= 1
                months += 12

            age = {
                "years": years,
                "months": months,
                "days": days
            }

    return render_template("index.html", age=age)


if __name__ == "__main__":
    app.run(debug=True)

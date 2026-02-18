from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    year = int(request.form["year"])

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        result = str(year) + " is a Leap Year"
    else:
        result = str(year) + " is Not a Leap Year"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request, render_template
from predict import predict_message

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    score = 0
    msg = ""
    if request.method == "POST":
        msg = request.form.get("message")
        if msg:
            result, score = predict_message(msg)
    return render_template("index.html", result=result, score=score, message=msg)

if __name__ == "__main__":
    app.run(debug=True)
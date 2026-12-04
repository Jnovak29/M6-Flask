from flask import Flask, render_template
import logic

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/report")
def report():

    learner = "Sunny"

    progress = logic.get_progress(learner)

    return render_template(
        "report.html",
        learner=learner,
        progress=progress
    )

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
import logic

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/activity", methods=["GET", "POST"])
def activity():

    message = None

    a, operation, b, answer = logic.generate_problem()

    if request.method == "POST":

        learner = request.form.get("learner")

        user_answer = request.form.get("answer")

        if logic.submit_answer(
            learner,
            user_answer,
            answer
        ):
            message = "Correct!"
        else:
            message = f"Incorrect! The answer was {answer}"

    return render_template(
        "activity.html",
        a=a,
        operation=operation,
        b=b,
        message=message
    )


@app.route("/report", methods=["GET", "POST"])
def report():

    learner = None
    progress = None

    if request.method == "POST":
        learner = request.form.get("learner")
        progress = logic.get_progress(learner)

    return render_template(
        "report.html",
        learner=learner,
        progress=progress
    )



if __name__ == "__main__":
    app.run(debug=True)
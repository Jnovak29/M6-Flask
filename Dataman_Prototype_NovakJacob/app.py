from flask import Flask, render_template, request, redirect, url_for, flash
import logic

app.secret_key = "dataman-secret"
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/activity", methods=["GET", "POST"])
def activity():

    a, operation, b, answer = logic.generate_problem()

    if request.method == "POST":

        learner = request.form.get("learner")
        user_answer = request.form.get("answer")

        if logic.submit_answer(
            learner,
            user_answer,
            answer
        ):
            flash("Correct!")
        else:
            flash(f"Incorrect! The answer was {answer}")

        return redirect(url_for("activity"))

    return render_template(
        "activity.html",
        a=a,
        operation=operation,
        b=b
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
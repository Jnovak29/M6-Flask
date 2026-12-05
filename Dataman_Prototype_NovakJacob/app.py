from flask import Flask, render_template, request, redirect, url_for, flash, session
import logic

app = Flask(__name__)
app.secret_key = "dataman-secret"


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/activity", methods=["GET", "POST"])
def activity():


    if request.method == "POST":
        learner = request.form.get("learner")
        user_answer = request.form.get("answer")
        answer = session.get("answer")

        # Debug only (not sure if you wanted me to add this in as well)
        print("POST: ", user_answer,"expected:", answer, flush=True)
        if answer is None:
            flash("Session expired -- try a new problem.")
            return redirect(url_for("activity"))


        if logic.submit_answer(
            learner,
            user_answer,
            answer
        ):
            flash("Correct!")
        else:
            flash(f"Incorrect! The answer was {answer}")

        return redirect(url_for("activity"))

    a, operation, b, answer = logic.generate_problem()
    session["answer"] = answer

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
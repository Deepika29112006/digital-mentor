from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "digital_mentor_secret_key"

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# ================= Home =================
@app.route("/")
def home():
    return render_template("index.html")


# ================= Form =================
@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        session.clear()  # 🔴 IMPORTANT: clear old data

        session["year"] = request.form.get("year")
        session["goal"] = request.form.get("goal")
        session["time"] = int(request.form.get("time", 0))

        if session["goal"] == "job":
            session["skill"] = "Python + DSA + Projects"
            session["advice"] = "Code daily and focus more on projects than certificates."
        elif session["goal"] == "higher":
            session["skill"] = "Core Subjects + Aptitude + Revision"
            session["advice"] = "Strong fundamentals and regular revision are the keys to success."
        else:
            session["skill"] = "One Skill with Full Focus"
            session["advice"] = "Master one skill deeply before moving to the next."

        # Initialize weekly tracker
        session["weekly_progress"] = {day: False for day in DAYS}

        return redirect(url_for("mentor"))

    return render_template("form.html")


# ================= Mentor =================
@app.route("/mentor")
def mentor():
    if "goal" not in session:
        return redirect("/form")

    time = session["time"]
    goal = session["goal"]

    if time >= 6 and goal == "job":
        ai_recommendation = "Build 1–2 strong projects and practice DSA daily."
    elif time < 3 and goal == "job":
        ai_recommendation = "Focus on one skill and stay consistent."
    elif goal == "higher":
        ai_recommendation = "Revise core subjects and practice previous papers."
    else:
        ai_recommendation = "Track your weekly progress consistently."

    morning = f"{round(time * 0.4, 1)} hrs – Core study" if time else "Not defined"
    afternoon = f"{round(time * 0.4, 1)} hrs – Practice" if time else "Not defined"
    night = f"{round(time * 0.2, 1)} hrs – Revision" if time else "Not defined"

    quote = random.choice([
        "Small steps every day lead to big success.",
        "Consistency beats talent.",
        "Your future depends on what you do today.",
        "Discipline builds freedom."
    ])

    return render_template(
        "mentor.html",
        year=session["year"],
        goal=goal,
        time=time,
        skill=session["skill"],
        advice=session["advice"],
        ai_recommendation=ai_recommendation,
        morning=morning,
        afternoon=afternoon,
        night=night,
        quote=quote
    )


# ================= Weekly Tracker =================
@app.route("/weekly", methods=["GET", "POST"])
def weekly_progress():
    if "weekly_progress" not in session:
        return redirect("/form")

    if request.method == "POST":
        updated = {}
        for day in DAYS:
            updated[day] = True if request.form.get(day) else False
        session["weekly_progress"] = updated

    completed = sum(session["weekly_progress"].values())
    percentage = int((completed / 7) * 100)

    return render_template(
        "weekly.html",
        progress=session["weekly_progress"],
        percentage=percentage
    )


# ================= Dashboard =================
@app.route("/dashboard")
def dashboard():
    if "goal" not in session:
        return redirect("/form")

    weekly = session.get("weekly_progress", {})
    completed = sum(weekly.values())
    percentage = int((completed / 7) * 100) if weekly else 0

    return render_template(
        "dashboard.html",
        goal=session["goal"],
        time=session["time"],
        skill=session["skill"],
        advice=session["advice"],
        weekly_percentage=percentage
    )


# ================= Daily Plan =================
@app.route("/daily_plan")
def daily_plan():
    if "time" not in session:
        return redirect("/form")
    return render_template("daily_plan.html", time=session["time"])


# ================= Motivation =================
@app.route("/motivation")
def motivation():
    return render_template("motivation.html")


# ================= Resources =================
@app.route("/resources")
def resources():
    return render_template("resources.html")


# ================= Run =================
if __name__ == "__main__":
    app.run(debug=True)

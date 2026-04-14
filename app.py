from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# ---------------- WELCOME ----------------
@app.route("/")
def welcome():
    return render_template("welcome.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return redirect("/main")
    return render_template("login.html")


# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        return redirect("/main")
    return render_template("signup.html")


# ---------------- MAIN PAGE ----------------
@app.route("/main")
def main_page():
    return render_template("main.html")


# ---------------- DASHBOARD (HEALTH) ----------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ================= FITNESS =================
@app.route("/fitness")
def fitness():
    return render_template("fitness.html")


@app.route("/fitness_predict", methods=["POST"])
def fitness_predict():

    goal = request.form["goal"]

    if goal == "weight_loss":
        workout = "Running + HIIT + Skipping (30 min/day)"
        diet = "Low carb, high protein food"
        calories = "1800 kcal/day"
    elif goal == "muscle_gain":
        workout = "Gym + Weight training + Pushups"
        diet = "High protein diet (eggs, chicken, paneer)"
        calories = "2500 kcal/day"
    else:
        workout = "Walking + Yoga + Light exercise"
        diet = "Balanced diet (fruits, vegetables)"
        calories = "2000 kcal/day"

    return render_template(
        "result.html",
        result="Fitness Plan",
        risk=calories,
        diet=diet,
        precaution="Follow daily routine for 30-60 days",
        exercise=workout
    )


# ================= DIET =================
@app.route("/diet")
def diet():
    return render_template("diet.html")


@app.route("/diet_predict", methods=["POST"])
def diet_predict():

    goal = request.form["goal"]
    food = request.form["food"]

    if goal == "weight_loss":
        diet_plan = "Oats, fruits, vegetables, salad"
        calories = "1500-1800 kcal/day"
    elif goal == "muscle_gain":
        diet_plan = "Eggs, chicken, paneer, milk, rice"
        calories = "2200-2800 kcal/day"
    elif goal == "diabetes":
        diet_plan = "Low sugar foods, green vegetables"
        calories = "1600-1800 kcal/day"
    else:
        diet_plan = "Balanced diet: rice, roti, vegetables"
        calories = "2000 kcal/day"

    if food == "veg":
        extra = "Vegetarian diet only"
    elif food == "nonveg":
        extra = "Includes eggs, chicken, fish"
    else:
        extra = "Balanced veg + non-veg"

    return render_template(
        "result.html",
        result="Diet Plan",
        risk=calories,
        diet=diet_plan,
        precaution="Follow plan for 30 days",
        exercise=extra
    )


# ================= BEAUTY =================
@app.route("/beauty")
def beauty():
    return render_template("beauty.html")


@app.route("/beauty_predict", methods=["POST"])
def beauty_predict():

    skin = request.form["skin"]
    problem = request.form["problem"]

    # Skin routine logic
    if skin == "oily":
        routine = "Use face wash twice, oil-free moisturizer, sunscreen"
    elif skin == "dry":
        routine = "Use hydrating cleanser, moisturizer, night cream"
    elif skin == "normal":
        routine = "Basic cleanser + moisturizer + sunscreen"
    else:
        routine = "Gentle skincare routine with hydration focus"

    # Problem logic
    if problem == "acne":
        advice = "Use salicylic acid face wash, avoid oily food"
    elif problem == "dark spots":
        advice = "Use vitamin C serum, sunscreen daily"
    elif problem == "dark circles":
        advice = "Sleep 7-8 hours, use eye cream"
    else:
        advice = "Maintain healthy diet and hydration"

    return render_template(
        "result.html",
        result="Beauty Care Plan",
        risk="Skin Improvement Plan",
        diet="Drink 2-3L water + fruits + green vegetables",
        precaution=routine,
        exercise=advice
    )


if __name__ == "__main__":
    app.run(debug=True)
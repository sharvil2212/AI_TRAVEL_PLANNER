from flask import Flask, render_template, request
from graph import graph

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/planner")
def planner():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/plan", methods=["POST"])
def plan():

    destination = request.form["destination"]

    days = int(request.form["days"])

    budget = int(request.form["budget"])

    travellers = int(request.form["travellers"])

    state = {
        "destination": destination,
        "days": days,
        "budget": budget,
        "travellers": travellers,
        "itinerary": "",
        "hotels": "",
        "total_budget": ""
    }

    result = graph.invoke(state)

    return render_template(
        "result.html",
        itinerary=result["itinerary"],
        hotels=result["hotels"],
        budget=result["total_budget"]
    )


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
from benchmark import run_benchmark

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("benchmark.html")


@app.route("/run", methods=["POST"])
def run():

    city = request.form["city"]

    result = run_benchmark(city)

    return render_template(
        "benchmark.html",
        benchmark=result,
        city=city
    )


if __name__ == "__main__":

    app.run(debug=True, port=5001)
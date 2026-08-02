from flask import Flask, render_template, request, jsonify
from weather import get_weather

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/weather", methods=["POST"])
def weather():

    city = request.form["city"]

    data = get_weather(city)

    if data is None:
        return render_template(
            "index.html",
            error="Không tìm thấy thành phố!"
        )

    return render_template(
        "index.html",
        weather=data
    )


@app.route("/api/weather")
def api_weather():

    city = request.args.get("city", "Hanoi")

    use_cache = request.args.get("cache", "true").lower() == "true"

    data = get_weather(city, use_cache)

    if data is None:
        return jsonify({"error": "City not found"}), 404

    return jsonify(data)
if __name__ == "__main__":
    app.run(debug=True, port=5000)
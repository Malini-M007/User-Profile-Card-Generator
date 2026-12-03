
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_profile():

    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name or not bio:
        return render_template(
            "index.html",
            error="Name and bio are required."
        )

    profile = {
        "name": name,
        "bio": bio,
        "image_url": image_url
    }

    return render_template(
        "index.html",
        profile=profile
    )


if __name__ == "__main__":
    app.run(debug=True, port=5055)

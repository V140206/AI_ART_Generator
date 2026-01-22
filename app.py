from flask import Flask, render_template, request
import sys, os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from generate import generate_art

app = Flask(
    __name__,
    template_folder="../FRONTEND",
    static_folder="../static"
)

@app.route("/", methods=["GET", "POST"])
def home():
    image_file = None
    if request.method == "POST":
        image_file = generate_art()
    return render_template("index.html", image_file=image_file)

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    name = request.args.get("name", "World")
    return render_template("index.html", name=name)

@app.route("/add/<int:a>/<int:b>")
def add(a, b):
    result = a + b
    return {"a": a, "b": b, "result": result}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)


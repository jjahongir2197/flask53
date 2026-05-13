from flask import Flask, render_template, request

app = Flask(__name__)

notes = []

@app.route("/", methods=["GET", "POST"])
def home():

    result = notes

    if request.method == "POST":

        title = request.form.get("title")
        query = request.form.get("search")

        if title:
            notes.append(title)

        if query:
            result = [n for n in notes if query.lower() in n.lower()]

    return render_template("index.html", notes=result)

if __name__ == "__main__":
    app.run(debug=True)

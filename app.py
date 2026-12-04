from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)
notes = []

HTML = """
<h1>📝 Quick Note App</h1>
<form method="POST">
<input name="note" placeholder="Type your note..." required>
<button>Add</button>
</form>
<ul>
{% for n in notes %}
<li>{{ n }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        notes.append(request.form["note"])
        return redirect("/")
    return render_template_string(HTML, notes=notes)

if __name__ == "__main__":
    app.run(debug=True)

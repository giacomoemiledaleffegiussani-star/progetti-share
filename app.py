from flask import Flask, render_template # Aggiungi "render_template"

app = Flask(__name__)

@app.route("/")
def home():
    # Invece di scrivere testo qui, gli diciamo di aprire il file HTML
    return render_template("index.html") 

if __name__ == "__main__":
    app.run(debug=True)
    
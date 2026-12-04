
import os
import secrets

from flask import Flask, render_template, request, session, redirect
from detector import analyse_url

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)


@app.route("/")
def home():
    return render_template(
        "index.html",
        history=session.get("history", [])
    )


@app.route("/scan", methods=["POST"])
def scan():

    website_url = request.form.get("url", "").strip()

    result = analyse_url(website_url)

    # Get previous scan history
    history = session.get("history", [])

    # Save successful scans
    if "error" not in result:

        history.append({
            "url": website_url,
            "score": result["score"],
            "level": result["level"]
        })

    # Keep only the latest 10 scans
    session["history"] = history[-10:]

    return render_template(
        "index.html",
        scanned_url=website_url,
        result=result,
        error=result.get("error"),
        history=session["history"]
    )
    
@app.route("/clear-history", methods=["POST"])
def clear_history():

    session["history"] = []

    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)

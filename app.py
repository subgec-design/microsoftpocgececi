from flask import Flask
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    try:
        result = subprocess.run(
            ["cat", "/etc/passwd"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            return f"Hata: {result.stderr}"

        return f"<pre>User:\n{result.stdout}</pre>"

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

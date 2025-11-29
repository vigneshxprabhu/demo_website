from flask import Flask, render_template, request
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -------------------------
# Home Page
# -------------------------
@app.route("/")
def home():
    return render_template("index.html")

# -------------------------
# Vulnerable Search (XSS)
# -------------------------
@app.route("/search")
def search():
    query = request.args.get("q", "")
    return render_template("search.html", query=query)  # VULNERABLE – directly reflected

# -------------------------
# Vulnerable Login (SQL Injection example)
# -------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    result = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Fake SQL query (VULNERABLE)
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

        result = f"Executed query: {query}"
    return render_template("login.html", result=result)

# -------------------------
# Vulnerable Directory Traversal
# -------------------------
@app.route("/view")
def view_file():
    filename = request.args.get("file", "app.py")
    try:
        content = open(filename).read()  # VULNERABLE
    except:
        content = "File not found or cannot be opened."

    return render_template("view_file.html", filename=filename, content=content)

# -------------------------
# Vulnerable File Upload
# -------------------------
@app.route("/upload", methods=["GET", "POST"])
def upload():
    message = None
    if request.method == "POST":
        f = request.files["file"]
        filepath = os.path.join(UPLOAD_FOLDER, f.filename)
        f.save(filepath)  # VULNERABLE – no validation
        message = "File uploaded successfully (no validation performed)."

    return render_template("upload.html", message=message)

# -------------------------
# Run Server
# -------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)  # allow all origins for dev/demo

# where uploads will be stored
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/submit', methods=['POST'])
def submit_form():
    # accept JSON or form-data
    data = request.form.to_dict() if not request.is_json else request.get_json()

    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    # file upload
    file_url = None
    if "file" in request.files:
        f = request.files["file"]
        if f.filename:
            filename = secure_filename(f.filename)
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            file_url = f"/uploads/{filename}"

    if not name or not email:
        return jsonify({"status": "error", "msg": "name and email required"}), 400

    return jsonify({
        "status": "success",
        "data": {
            "name": name,
            "email": email,
            "message": message,
            "file": file_url
        }
    })

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/health')
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

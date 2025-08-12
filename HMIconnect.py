from flask import Flask, request, send_from_directory, jsonify
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/ping', methods=['GET'])
def ping():
    return 'pong', 200

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return {'error': 'No image file provided'}, 400
    file = request.files['image']
    file.save(os.path.join(UPLOAD_FOLDER, file.filename))
    return {'status': 'uploaded', 'filename': file.filename}, 200

@app.route('/download/<filename>', methods=['GET'])
def download_image(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/list', methods=['GET'])
def list_images():
    files = os.listdir(UPLOAD_FOLDER)
    return jsonify(files)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

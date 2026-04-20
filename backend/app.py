from flask import Flask, request, send_file
import os
from crypto import encrypt_data, decrypt_data
from stego import encode_image, decode_image

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.route('/')
def home():
    return "Server is Running 🚀"

@app.route('/encrypt', methods=['POST'])
def encrypt():
    file = request.files['file']
    image = request.files['image']
    password = request.form['password']

    file_data = file.read()

    encrypted_data = encrypt_data(file_data, password)

    output_image_path = os.path.join(UPLOAD_FOLDER, "encoded.png")
    image_path = os.path.join(UPLOAD_FOLDER, image.filename)

    image.save(image_path)

    encode_image(image_path, encrypted_data, output_image_path)

    return send_file(output_image_path, as_attachment=True)


@app.route('/decrypt', methods=['POST'])
def decrypt():
    image = request.files['image']
    password = request.form['password']

    image_path = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(image_path)

    encrypted_data = decode_image(image_path)
    decrypted_data = decrypt_data(encrypted_data, password)

    output_file = os.path.join(UPLOAD_FOLDER, "output_file")

    with open(output_file, "wb") as f:
        f.write(decrypted_data)

    return send_file(output_file, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
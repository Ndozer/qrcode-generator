from __future__ import annotations

import base64
import io
import os

import qrcode
from flask import Flask, render_template, request

app = Flask(__name__)


def generate(info: str, file_path: str) -> str:
    """Generate and save a QR code, then return its PNG image as base64."""
    qr_code = qrcode.QRCode()
    qr_code.add_data(info)
    qr_code.make(fit=True)
    image = qr_code.make_image()

    if os.path.isdir(file_path):
        file_path = os.path.join(file_path, "Qrcode.png")
    elif not file_path.lower().endswith((".png", ".jpg", ".jpeg")):
        file_path += ".png"

    image.save(file_path)

    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


@app.route("/")
def home():
    return render_template("Qrcode.html")


@app.route("/submit", methods=["POST"])
def submit():
    data = request.form.get("text")
    file_name = request.form.get("file")
    code = generate(data, file_name)
    return render_template("Qrcode.html", results=code)


if __name__ == "__main__":
    app.run(debug=True)

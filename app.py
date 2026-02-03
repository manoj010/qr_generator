from flask import Flask, render_template, request
import qrcode
import os

app = Flask(__name__)

QR_FOLDER = "static/qr"

def generate_qr(link: str, filename: str):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(link)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(os.path.join(QR_FOLDER, filename))


@app.route("/", methods=["GET", "POST"])
def index():
    qr_image = None

    if request.method == "POST":
        link = request.form.get("link")
        name = request.form.get("name") or "qr_code"

        filename = f"{name}_qr.png"
        generate_qr(link, filename)
        qr_image = filename

    return render_template("index.html", qr_image=qr_image)


if __name__ == "__main__":
    os.makedirs(QR_FOLDER, exist_ok=True)
    app.run(debug=True)

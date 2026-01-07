from flask import Flask, request, render_template, send_file
import os
import cv2

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]
        width = int(request.form["width"])
        height = int(request.form["height"])
        effect = request.form["effect"]

        upload_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(upload_path)


        img = cv2.imread(upload_path)

        resized = cv2.resize(img, (width, height))

        if effect == "gray":
            resized = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

        elif effect == "blur":
            resized = cv2.GaussianBlur(resized, (15, 15), 0)

        elif effect == "edge":
            resized = cv2.Canny(resized, 100, 200)

        output_path = os.path.join(OUTPUT_FOLDER, file.filename)
        cv2.imwrite(output_path, resized)

        return render_template("index.html", original=upload_path, output=output_path)
    return render_template("index.html")

if __name__ == "__main__":
    app.run()

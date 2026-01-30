from flask import Flask, render_template, redirect, url_for, request
import uuid
import os

UPLOAD_FOLDER = 'user_uploads'

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create", methods=["GET", "POST"])
def create():
    myid = str(uuid.uuid4())

    if request.method == "POST":
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")

        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        os.makedirs(folder_path, exist_ok=True)

        # Save description text
        with open(os.path.join(folder_path, "desc.txt"), "w") as f:
            f.write(desc)

        input_files = []
        i = 1

        # Save images in correct order
        for key, file in request.files.items():
            if file and file.filename:
                filename = f"image_{i}.jpg"
                file.save(os.path.join(folder_path, filename))
                input_files.append(filename)
                i += 1

        # Create input.txt for FFmpeg
        with open(os.path.join(folder_path, "input.txt"), "w") as f:
            for img in input_files:
                f.write(f"file '{img}'\n")
                f.write("duration 1\n")

        return redirect(url_for("gallery"))


    return render_template("create.html", myid=myid)


@app.route("/gallery")
def gallery():
    os.makedirs("static/reels", exist_ok=True)
    reels = os.listdir("static/reels")
    return render_template("gallery.html", reels=reels)


if __name__ == "__main__":
    app.run(debug=True)

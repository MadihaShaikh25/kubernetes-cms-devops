from flask import Flask, request, render_template_string

app = Flask(__name__)

contents = []

html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Mini Blog CMS</title>
    <style>
        body {
            font-family: Arial;
            background: #0f172a;
            color: white;
            padding: 30px;
        }
        h1 {
            text-align: center;
            color: #38bdf8;
        }
        .container {
            display: flex;
            gap: 30px;
        }
        .form-section, .content-section {
            width: 50%;
        }
        input, textarea {
            width: 100%;
            padding: 10px;
            margin-top: 10px;
            border-radius: 8px;
            border: none;
        }
        button {
            margin-top: 10px;
            padding: 10px;
            background: #38bdf8;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
        .card {
            background: #1e293b;
            padding: 15px;
            margin-top: 15px;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<h1>✨ Mini Blog CMS</h1>

<div class="container">

    <div class="form-section">
        <h2>Add Post</h2>
        <form method="POST">
            <input type="text" name="title" placeholder="Title" required>
            <textarea name="description" placeholder="Write something..." required></textarea>
            <button type="submit">Publish</button>
        </form>
    </div>

    <div class="content-section">
        <h2>📌 Posts</h2>
        {% for content in contents %}
            <div class="card">
                <h3>{{ content.title }}</h3>
                <p>{{ content.description }}</p>
            </div>
        {% endfor %}
    </div>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        contents.append({"title": title, "description": description})

    return render_template_string(html_template, contents=contents)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
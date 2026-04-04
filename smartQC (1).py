from flask import Flask, render_template, request
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return "No file part"

    file = request.files['image']

    if file.filename == '':
        return "No selected file"

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Dummy prediction
    import random
    result = random.choice(["Good Product ✅", "Defective Product ❌"])

    # Color for UI
    color = "green" if "Good" in result else "red"

    return render_template('index.html', result=result, image=filepath, color=color)

if __name__ == "__main__":
    app.run(debug=True)
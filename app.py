from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # This automatically searches inside the templates/ folder
    return render_template('index.html')

if __name__ == '__main__':
    # host='0.0.0.0' makes the app visible to your home Wi-Fi network
    app.run(host='0.0.0.0', port=5000, debug=True)


from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # This automatically searches inside the templates/ folder
    return render_template('index.html')

@app.route('/cv')
def cv():
    return render_template('cv.html')

@app.route('/book')
def book():
    return render_template('book.html')

if __name__ == '__main__':
    # host='0.0.0.0' makes the app visible to your home Wi-Fi network
    app.run(host='0.0.0.0', port=8080, debug=True)


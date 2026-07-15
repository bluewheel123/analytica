from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/solutions')
def solutions():
    return render_template('solutions.html')

@app.route('/carbon-services')
def carbon_services():
    return render_template('carbon-services.html')

@app.route('/testing')
def testing():
    return render_template('testing.html')

@app.route('/carbon-testing')
def carbon_testing():
    return render_template('carbon-testing.html')

@app.route('/vautic')
def vautic():
    return render_template('vautic.html')

@app.route('/team')
def team():
    return render_template('team.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

from flask import Flask
@app.route('/')
def home():
    return "EMI App"
if __name__ == '__main__':
    app.run(debug=True)
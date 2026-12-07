from flask import Flask
@app.route('/')
def home():
    return "EMI App"
@app.route('/health')
def health():
    return "Active"
@app.route('/repayment')
def repayment():
    return "Repayment"
@app.route('/emiplan')
def emiplan():
    return "EMI Plan"
@app.route('/profile')
def profile():
    return "Profile"
@app.route('/admin')
def admin():
    return "Admin control"
@app.route('/loan')
def loan():
    return "Loan tracking"
if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "UIT RGPV TNP Server is Running Successfully 🚀"

@app.route('/student')
def student():
    return {"name": "Shivam", "role": "TNP Tech Team"}

if __name__ == '__main__':
    app.run(port=3000)
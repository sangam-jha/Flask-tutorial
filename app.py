from flask import Flask 

app  = Flask(__name__)

@app.route('/')
def home():
    return "hello world "

@app.route('/users')
def users():
    return "this is the users page "

@app.route('/user/<username>')
def user(username):
    return f"this is the user page for {username} "


@app.route('/students/<name>/<course>')
def students(name, course):
    return f"this is the student page for {name} in {course}"

@app.route('/contact')
def contact():
    return "this is the contact page "

if __name__ == '__main__':
    app.run(debug=True)
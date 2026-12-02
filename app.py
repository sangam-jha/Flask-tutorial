from flask import Flask 
from uuid import UUID

app  = Flask(__name__)

@app.route('/')
def home():
    return "hello world "

@app.route('/users/<int:id>')
def users(id):
    return f"this is the users page : id {id} "

@app.route('/price/<float:amount>')
def price(amount):
    return f" this is the price of prouct : {amount}"


@app.route('/vp/<string:names>')
def vp(names):
    return f" this is the price of prouct : {names}"

@app.route('/files/<path:filename>')
def files(filename):
    return f" this is the file : {filename}"

@app.route('/user/<username>')
def user(username):
    return f"this is the user page for {username} "


@app.route('/students/<name>/<course>')
def students(name, course):
    return f"this is the student page for {name} in {course}"

@app.route('/faculty/<uuid:faculty_id>')
def faculty(faculty_id):
    return str(faculty_id)


@app.route('/contact')
def contact():
    return "this is the contact page "












if __name__ == '__main__':
    app.run(debug=True)
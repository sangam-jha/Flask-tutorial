from flask import Flask , request, render_template


app  = Flask(__name__)

@app.route('/')
def home():    
    names  = ['Sangamesh', 'Rohit', 'Ramesh', 'Suresh']
    student = {'name': 'John', 'age': 20, 'city': 'New York', 'hobbies': ['reading', 'traveling', 'swimming']}
    return render_template('index.html', names=names, student=student)


if __name__ == '__main__':
    app.run(debug=True)
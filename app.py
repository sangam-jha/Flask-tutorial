from flask import Flask , request, render_template


app  = Flask(__name__)

@app.route('/')
def index():    
    name = "mohit kumar"
    age=45
    city="delhi"
    return render_template('index.html', name=name, age=age, city=city)


if __name__ == '__main__':
    app.run(debug=True)
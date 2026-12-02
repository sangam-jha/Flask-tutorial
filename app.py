from flask import Flask , request, render_template , redirect , url_for


app  = Flask(__name__)

@app.route('/')
def home():    
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact',methods=['GET','POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('username',"").strip()
        email= request.form.get('useremail',"").strip()
        age = request.form.get('age',"").strip()

        if not name:
            return "Please enter your name"
        if not email:
            return "Please enter your email"
        if not age :
            return "Please enter your age"
        if not age.isdigit():
            return "please enter valid age"
        age = int(age)
        return redirect(url_for('success'))
        
        
        
    return render_template('contact.html')

@app.route('/search')
def search():
    query  = request.args.get('query')
    return f"you searched for : {query}"

@app.route('/reg-route-success')
def success():
    return "registeation sucessfull"



if __name__ == '__main__':
    app.run(debug=True)
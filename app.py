from flask import Flask , request, render_template , redirect , url_for, flash,session
import os

from dotenv import load_dotenv


load_dotenv()



app  = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
appname = os.getenv("APP_NAME")

@app.route('/login')
def login():
    session['user'] = "sangam"
    return f"Login successfull  {appname}" 

@app.route('/dashboard')
def dashboard():
    username = session.get('user')
    if not username:
        return "please login first "
    return f"Welcome, {username}!"

@app.route('/logout')
def logout():
    session.pop("username",None)
    return " logout successfull "


@app.route('/upload',methods=['POST','GET'])
def upload():
    if request.method == "POST":
        file   = request.files.get('file')
        if not file:
            return "please select a file to upload "
        if file.filename == "":
            return "please select a file to upload "
        # save the file to a desired location
        file.save(os.path.join(UPLOAD_FOLDER,file.filename))

        return f"file {file.filename} uploaded successfully"
    return render_template('upload.html')





@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

@app.route('/test-500')
def test_500():
    result = 1/0  # This will raise a ZeroDivisionError
    return str(result)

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
            flash("name is requeired ", "danger")
            return redirect(url_for('contact'))
        if not email:
            flash("email is required ", "danger")
            return redirect(url_for('contact'))
        if not age :
            flash("age is required ", "danger")
            return redirect(url_for('contact'))
        if not age.isdigit():
            flash("please enter a valid age", "danger")
            return redirect(url_for('contact'))
        # age = int(age)
        flash("registration successfful", "success")


        # return redirect(url_for('success'))
        
        
        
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
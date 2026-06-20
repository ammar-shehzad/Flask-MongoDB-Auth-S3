from flask import Flask,render_template,redirect,url_for,request,flash
from pymongo import MongoClient
from bson import ObjectId
port=3001
appurl=f"http://127.0.0.1:{port}"
client=MongoClient("mongodb://localhost:27017/")
db=client["AmmarLmsDb"]
loginCollection=db["login"]


app=Flask(__name__)
app.secret_key="2309c1Ammar"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/signup",methods=["GET","POST"])
def signup():
    if request.method=="POST":
        signupData={
            "name":request.form["name"],
            "email":request.form["email"],
            "password":request.form["password"],
            "role":"user"
        }
        loginCollection.insert_one(signupData)
        flash("User Sign Up SuccessFully")
        return render_template("login.html")
    return render_template("signup.html")

@app.route("/login",methods=["GET","POST"])
def login():
    if(request.method=="POST"):
        email=request.form["email"]
        password=request.form["password"]

        user=loginCollection.find_one({
            email:email,
            password:password
        })

        if user :
            flash("login Successfully")
            if user["role"]=="admin":
                return redirect(url_for("home"))
        else :
            return redirect(url_for("home"))
    else:
        flash("Invalid User Name Or Password")
        return render_template("login.html")


    
    return render_template("login.html")



if __name__=="__main__":
    app.run(debug=True,port=port)
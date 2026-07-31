from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)


# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

database = client["CollegeDB"]

students = database["students"]


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Store student data
@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    department = request.form["department"]
    gender = request.form["gender"]


    student_data = {

        "name": name,
        "email": email,
        "phone": phone,
        "department": department,
        "gender": gender

    }


    students.insert_one(student_data)


    return render_template("success.html", name=name)



if __name__ == "__main__":
    app.run(debug=True)
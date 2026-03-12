from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["sportsDB"]

bookings = db["bookings"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book")
def book():
    return render_template("booking.html")

@app.route("/add_booking", methods=["POST"])
def add_booking():

    data = {
        "user_name": request.form["user_name"],
        "facility": request.form["facility"],
        "date": request.form["date"],
        "time_slot": request.form["time_slot"],
        "duration": request.form["duration"],
        "status": "Confirmed"
    }

    bookings.insert_one(data)

    return redirect("/view_bookings")

@app.route("/view_bookings")
def view_bookings():

    all_bookings = bookings.find()

    return render_template("bookings.html", bookings=all_bookings)

@app.route("/delete/<id>")
def delete_booking(id):

    bookings.delete_one({"_id": ObjectId(id)})

    return redirect("/view_bookings")


if __name__ == "__main__":
    app.run(debug=True)
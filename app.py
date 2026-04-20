from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)


client = MongoClient("mongodb://localhost:27017/")
db = client["library_db"]
books_collection = db["books"]

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Add page
@app.route("/add")
def add_page():
    return render_template("add.html")

# adding book
@app.route("/add_book", methods=["POST"])
def add_book():
    title = request.form.get("title")
    author = request.form.get("author")

    books_collection.insert_one({
        "title": title,
        "author": author,
        "available": True
    })

    return redirect(url_for("view_page"))

# view all books
@app.route("/view")
def view_page():
    books = list(books_collection.find())
    return render_template("view.html", books=books)

# issue a book
@app.route("/issue/<id>", methods=["POST"])
def issue_book(id):
    books_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"available": False}}
    )
    return redirect(url_for("view_page"))

# return a book
@app.route("/return/<id>", methods=["POST"])
def return_book(id):
    books_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"available": True}}
    )
    return redirect(url_for("view_page"))

# delete a book
@app.route("/delete/<id>", methods=["POST"])
def delete_book(id):
    books_collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("view_page"))

if __name__ == "__main__":
    app.run(debug=True)
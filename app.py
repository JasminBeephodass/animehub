from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///orders.db'
app.config['SECRET_KEY'] = 'your_secret_key'

db = SQLAlchemy()
db.init_app(app)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    address = db.Column(db.String(200))
    package = db.Column(db.String(100))
    region = db.Column(db.String(100))
    total_price = db.Column(db.Float)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        address = request.form["address"]
        package = request.form["package"]
        region = request.form["region"]

        package_prices = {
            "Anniversary Comic Book": 400,
            "Comic Book Package": 800,
            "Anniversary Anime Package": 1500,
            "Deluxe Package": 3000,
            "Mystery Package": 1000
        }

        shipping_costs = {
            "North America": 150,
            "Europe": 200,
            "Asia": 100
        }

        total_price = package_prices[package] + shipping_costs[region]

        new_order = Order(name=name, address=address, package=package, region=region, total_price=total_price)
        db.session.add(new_order)
        db.session.commit()

        return redirect(url_for("success", price=total_price))

    return render_template("index.html")

@app.route("/success/<price>")
def success(price):
    return f"Order placed successfully! Total cost: GYD {price}"

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(os.path.join(app.root_path, 'static'), filename)

app = app

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

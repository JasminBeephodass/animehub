from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app import Order, app  
with app.app_context():
    orders = Order.query.all()
    print("\n--- ORDER LIST ---\n")
    for order in orders:
        print(f"ID: {order.id}")
        print(f"Name: {order.name}")
        print(f"Address: {order.address}")
        print(f"Package: {order.package}")
        print(f"Region: {order.region}")
        print(f"Total Price: GYD {order.total_price}")
        print("-----------------------------")

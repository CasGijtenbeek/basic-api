from flask import Flask, jsonify
import time

app = Flask(__name__)

errorCount = 0
maxErrorCount = 2

# Basic API endpoint
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Hello, welcome to my API!"
    })

# Get user information
@app.route("/user", methods=["GET"])
def get_user():
    user = {
        "id": 1,
        "name": "John",
        "age": 25
    }
    return jsonify(user)


@app.route("/orders", methods=["GET"])
def get_orders():
    orders = [
        {"id": 1, "item_desc": "Ipad", "price": 450, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 2, "item_desc": "Apple Pen", "price": 65, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 3, "item_desc": "Macbook Air", "price": 1200, "customer_id": "69beb8fa-be58-4834-8300-56cfc06059ef"},
    ]
    return jsonify(orders)


@app.route("/orders/sleep", methods=["GET"])
def get_orders_sleep():
    orders = [
        {"id": 1, "item_desc": "Ipad", "price": 450, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 2, "item_desc": "Apple Pen", "price": 65, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 3, "item_desc": "Macbook Air", "price": 1200, "customer_id": "69beb8fa-be58-4834-8300-56cfc06059ef"},
    ]
    time.sleep(10)
    return jsonify(orders)


@app.route("/orders/error", methods=["GET"])
def get_orders_error():
    orders = [
        {"id": 1, "item_desc": "Ipad", "price": 450, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 2, "item_desc": "Apple Pen", "price": 65, "customer_id": "97bdd832-b80f-4e84-90c6-99add74e57c1"},
        {"id": 3, "item_desc": "Macbook Air", "price": 1200, "customer_id": "69beb8fa-be58-4834-8300-56cfc06059ef"},
    ]

    global errorCount
    if errorCount == maxErrorCount:
        errorCount = 0
        return jsonify(orders)
    else: 
        errorCount += 1
        return jsonify({"error": "An error occurred"}), 500
    


@app.route("/orders/pc", methods=["GET"])
def get_orders_pc():
    orders = [
        {"id": 1, "item_desc": "Ipad", "price": 450, "customer_id": "7f30f3ae-780a-43bd-a8b6-6be1ae644835"},
        {"id": 2, "item_desc": "Apple Pen", "price": 65, "customer_id": "7f30f3ae-780a-43bd-a8b6-6be1ae644835"},
        {"id": 3, "item_desc": "Macbook Air", "price": 1200, "customer_id": "373f4da0-a570-4e37-8054-4a4758dc4b51"},
    ]
    return jsonify(orders)

if __name__ == "__main__":
    app.run(debug=True)

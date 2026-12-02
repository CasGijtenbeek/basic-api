from flask import Flask, jsonify

app = Flask(__name__)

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

if __name__ == "__main__":
    app.run(debug=True)
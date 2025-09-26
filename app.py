from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
users = {}

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200

@app.route("/users/<string:username>", methods=["GET"])
def get_user(username):
    user = users.get(username)
    if user:
        return jsonify({username: user}), 200
    return jsonify({"error": "User not found"}), 404

@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    username = data.get("username")
    if not username:
        return jsonify({"error": "Username required"}), 400
    if username in users:
        return jsonify({"error": "User already exists"}), 409
    users[username] = data
    return jsonify({"message": "User added", "user": data}), 201

@app.route("/users/<string:username>", methods=["PUT"])
def update_user(username):
    if username not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.json
    users[username].update(data)
    return jsonify({"message": "User updated", "user": users[username]}), 200

@app.route("/users/<string:username>", methods=["DELETE"])
def delete_user(username):
    if username not in users:
        return jsonify({"error": "User not found"}), 404
    del users[username]
    return jsonify({"message": f"User {username} deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)

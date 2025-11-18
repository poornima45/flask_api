from flask import Flask, request, jsonify
from colorama import Fore, Style

app = Flask(__name__)

# In-memory users list
users = {}

# Stylish Banner
BANNER = f"""
{Fore.CYAN}
╔═══════════════════════════════════════════════════════╗
║             WELCOME TO THE STYLISH API            ║
╠═══════════════════════════════════════════════════════╣
║          Created by Poornima | ELEVATE LAB            ║
╚═══════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""

print(BANNER)


def style_message(message):
    """Return beautiful colored messages."""
    return f"{Fore.GREEN}{message}{Style.RESET_ALL}"


@app.route('/')
def home():
    return jsonify({
        "message": "🌟 Welcome to Poornima's Stylish REST API!",
        "status": "Running Successfully 🔥"
    })


@app.route('/users', methods=['GET'])
def get_users():
    print(style_message("🔍 Fetching all users..."))
    return jsonify(users)


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    print(style_message(f"🔍 Looking for user {user_id}..."))
    if user_id in users:
        return jsonify(users[user_id])
    return jsonify({"error": "❌ User not found"}), 404


@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    user_id = data.get("id")

    if user_id in users:
        return jsonify({"error": "⚠ User already exists!"}), 400

    users[user_id] = {
        "name": data.get("name"),
        "email": data.get("email")
    }

    print(style_message(f"✅ Added user {user_id} successfully!"))
    return jsonify({
        "message": "🎉 User added successfully!",
        "user": users[user_id]
    }), 201


@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "❌ User not found"}), 404

    data = request.get_json()
    users[user_id]["name"] = data.get("name", users[user_id]["name"])
    users[user_id]["email"] = data.get("email", users[user_id]["email"])

    print(style_message(f"♻ Updated user {user_id}"))
    return jsonify({
        "message": "✨ User updated successfully!",
        "user": users[user_id]
    })


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "❌ User not found"}), 404

    del users[user_id]
    print(style_message(f"🗑 Deleted user {user_id}"))
    return jsonify({"message": "🧹 User deleted successfully!"})


if __name__ == '__main__':
    app.run(debug=True)

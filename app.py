"""
Combolist Generator Backend
A Flask application that generates combo lists based on user input keywords.
"""

import os
import random
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__, static_folder='static', template_folder='.')

# Enable CORS for frontend-backend communication
CORS(app)

# Predefined suffixes for combolist generation
SUFFIXES = [
    "review",
    "best",
    "vs",
    "alternative",
    "price",
    "deals",
    "for sale",
    "near me",
    "how to",
    "coupon",
    "discount",
    "guide",
    "tutorial",
    "comparison",
    "latest",
    "2025",
    "in 2025",
    "cheap",
    "free",
    "software",
    "app",
    "online",
    "download",
    "free trial",
    "subscription",
    "cost",
    "pricing",
    "reviews 2025",
    "best 2025",
    "top rated",
    "recommended",
    "popular",
    "trending",
    "new",
    "updated",
    "features",
    "benefits",
    "pros and cons",
    "comparison chart",
    "buying guide",
    "where to buy",
    "coupon code",
    "discount code",
    "promo code",
    "sale",
    "offer",
    "limited time",
    "exclusive",
    "special offer",
]


def generate_combolist(keyword, num_entries):
    """
    Generate a combolist by combining the keyword with predefined suffixes.

    Args:
        keyword (str): The base keyword to combine with suffixes.
        num_entries (int): The number of entries to generate.

    Returns:
        list: A list of generated combolist entries.
    """
    if not keyword or not isinstance(keyword, str):
        raise ValueError("Keyword must be a non-empty string.")

    if not isinstance(num_entries, int) or num_entries < 1:
        raise ValueError("Number of entries must be a positive integer.")

    keyword = keyword.strip().lower()

    # Generate combinations
    combinations = [f"{keyword} {suffix}" for suffix in SUFFIXES]

    # Shuffle to add randomness
    random.shuffle(combinations)

    # Truncate or pad to match requested number of entries
    if len(combinations) >= num_entries:
        return combinations[:num_entries]
    else:
        # If we need more entries than available suffixes, repeat with variations
        result = combinations.copy()
        while len(result) < num_entries:
            # Add variations with numbers or repeated suffixes
            for suffix in SUFFIXES:
                if len(result) < num_entries:
                    result.append(f"{keyword} {suffix} {len(result) // len(SUFFIXES) + 1}")
        return result[:num_entries]


@app.route('/', methods=['GET'])
def index():
    """Serve the main HTML page."""
    return render_template('index.html')


@app.route('/api/generate', methods=['POST'])
def generate():
    """
    API endpoint to generate a combolist.

    Expected JSON payload:
    {
        "keyword": "string",
        "num_entries": "integer"
    }

    Returns:
    {
        "status": "success" or "error",
        "combolist": [...] or "message": "error message"
    }
    """
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "status": "error",
                "message": "No JSON data provided."
            }), 400

        keyword = data.get('keyword', '').strip()
        num_entries = data.get('num_entries', 50)

        # Validate inputs
        if not keyword:
            return jsonify({
                "status": "error",
                "message": "Keyword is required and cannot be empty."
            }), 400

        try:
            num_entries = int(num_entries)
        except (ValueError, TypeError):
            return jsonify({
                "status": "error",
                "message": "Number of entries must be an integer."
            }), 400

        if num_entries < 1 or num_entries > 10000:
            return jsonify({
                "status": "error",
                "message": "Number of entries must be between 1 and 10000."
            }), 400

        # Generate combolist
        combolist = generate_combolist(keyword, num_entries)

        return jsonify({
            "status": "success",
            "combolist": combolist
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Internal server error: {str(e)}"
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy"}), 200


if __name__ == '__main__':
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

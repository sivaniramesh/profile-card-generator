from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)
profiles_store = []  # Temporary storage (use database in production)

@app.route('/')
def home():
    """Serve the frontend HTML form"""
    return render_template('index.html')  # Looks in templates/ folder

@app.route('/api/create-profile', methods=['POST'])
def create_profile():
    """
    ★ CORE POST HANDLER ★
    Receives profile data → processes it → returns formatted card
    """
    # STEP 1: Extract data from POST request body
    data = request.get_json()  # Parses JSON from request body [web:5]
    
    # STEP 2: Validate required fields
    if not data or not data.get('name') or not data.get('bio'):
        return jsonify({
            'success': False,
            'message': 'Name and bio are required'
        }), 400
    
    name = data['name'].strip()
    bio = data['bio'].strip()
    image_url = data.get('imageUrl', 'https://via.placeholder.com/150')
    
    # STEP 3: Process and format the data
    formatted_profile = {
        'name': name,
        'bio': bio,
        'imageUrl': image_url,
        'createdAt': datetime.now().isoformat(),
        'id': len(profiles_store) + 1
    }
    
    # STEP 4: Store (optional - for demo)
    profiles_store.append(formatted_profile)
    
    # STEP 5: Return JSON response to frontend [web:5]
    return jsonify({
        'success': True,
        'message': 'Profile card created!',
        'data': formatted_profile  # This goes back to frontend
    }), 200

if __name__ == '__main__':
    app.run(host='localhost', port=5000, debug=True)
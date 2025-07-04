from flask import jsonify
from app.prompts.personalize import create_notification_prompt

def student_json_to_tuple(student_json):
    if not isinstance(student_json, dict):
        raise TypeError("student_json must be a dictionary")
    
    required_fields = ['name', 'age', 'country', 'interests', 'performance', 
                      'preferred_time', 'religious_awareness', 'learning_style']
    
    for field in required_fields:
        if field not in student_json:
            raise KeyError(f"Missing required field: {field}")
    
    return (
        student_json['name'],
        student_json['age'],
        student_json['country'],
        student_json['interests'],
        student_json['performance'],
        student_json['preferred_time'],
        student_json['religious_awareness'],
        student_json['learning_style']
    )

def generate_notification_api(request, notify_agent):
    data = request.get_json()
    
    if not data or not data.get('student') or not data.get('goal'):
        return jsonify({"error": "Missing student or goal data"}), 400
    
    try:
        student_tuple = student_json_to_tuple(data['student'])
        prompt = create_notification_prompt(data['goal'], student_tuple)
        
        return jsonify({
            "message": notify_agent.query(prompt)
        }), 200
        
    except (KeyError, TypeError) as e:
        return jsonify({"error": f"Invalid student data: {str(e)}"}), 400

    
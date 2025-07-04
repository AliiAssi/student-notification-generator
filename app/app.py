from flask import Flask, request, jsonify
from app.api.v1.notification_api import generate_notification_api
from app.agents.notify import Notify

app = Flask(__name__)

notify_agent = Notify()

@app.route('/generate-notification', methods=['POST'])
def generate_notification_endpoint():
    return generate_notification_api(request, notify_agent)


@app.route('/')
def index():
    return jsonify({"message": "Notification API is running!"})


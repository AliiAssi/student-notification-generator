# PersonalizeBot

AI-powered personalized notification system for educational content delivery.

## Features

- **Personalized Notifications**: AI-generated notifications tailored to student profiles
- **Multi-Language Support**: Arabic and English content generation
- **Cultural Awareness**: Considers religious and cultural contexts
- **Educational Focus**: Designed for learning content delivery

## Installation

```bash
git clone https://github.com/AliiAssi/personalize-bot.git
cd personalize-bot
pip install -r requirements.txt
python run.py
```

## API Usage

### POST /api/generate-notification

**Request:**
```json
{
  "student": {
    "name": "علي",
    "age": 12,
    "country": "مصر",
    "interests": ["الرياضة"],
    "performance": "جيد",
    "preferred_time": "14:53",
    "religious_awareness": "متوسط",
    "learning_style": "نصي"
  },
  "goal": {
    "content_type": "قصة",
    "content_name": "قصة الأرنب والسلحفاة"
  }
}
```

**Response:**
```json
{
  "message": "Personalized notification message ^_^"
}
```

## Student Profile Fields

- `name`: Student's name
- `age`: Student's age
- `country`: Student's country
- `interests`: Array of interests
- `performance`: Academic performance level
- `preferred_time`: Notification time (HH:MM)
- `religious_awareness`: Religious awareness level
- `learning_style`: Preferred learning style

## Example Usage

```bash
curl -X POST http://localhost:5000/api/generate-notification \
  -H "Content-Type: application/json" \
  -d @student_data.json
```

## Project Structure

```
├── .env
├── .gitignore
├── api sample.txt
├── app/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── notify.py
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── notification_api.py
│   ├── app.py
│   ├── clients/
│   │   ├── __init__.py
│   │   └── gemini.py
│   ├── prompts/
│   │   ├── __init__.py
│   │   └── personalize.py
│   ├── routes/
│   │   └── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   └── gemini_config.py
│   ├── static/
│   └── templates/
├── docs/
├── requirements.txt
├── run.py
```
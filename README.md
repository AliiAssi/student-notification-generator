# Student notification generator

A small Flask API that writes short, encouraging Arabic notifications for students on a learning platform. Each one is based on the student's profile and the lesson you want them to open. Built with Google Gemini.

## What it adapts to

- **Name and interests:** the message greets the student by name and can draw on what they like.
- **Age:** students under 13 get 2 or 3 emojis, older ones get one.
- **Learning style:** if the content matches how the student likes to learn, such as a story for a reader, the message says so.
- **Study time:** if it is the student's preferred time, the message invites them to start now.
- **Religious awareness:** the wording is more careful when this is set to high.

## Run it

You need Python 3 and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/AliiAssi/student-notification-generator.git
cd student-notification-generator
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
echo "GENAI_API_KEY=your_key" > .env
python run.py
```

## Use it

Send a `POST` request to `/generate-notification`. The repo includes an example body in `api sample.txt`:

```bash
curl -X POST http://localhost:5000/generate-notification \
  -H "Content-Type: application/json" \
  -d @"api sample.txt"
```

The body has two parts, and every student field is required:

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

The answer has this shape:

```json
{ "message": { "notification": "..." } }
```

## Where things are

| Path | What it is |
|---|---|
| `app/prompts/personalize.py` | Builds the Arabic prompt from the profile |
| `app/settings/gemini_config.py` | Model settings and response schema |
| `app/api/v1/notification_api.py` | Checks the request and returns the message |

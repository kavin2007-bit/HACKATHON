import requests
import json

response = requests.post(
    'http://localhost:8000/chat/ask',
    json={
        'question': 'What is Python?',
        'use_search': False
    }
)

result = response.json()
print(json.dumps(result, indent=2))

# ─────────────────────────────────────────────
#  JSON HANDLING
# ─────────────────────────────────────────────

import json
from pathlib import Path
from datetime import datetime

# ── Python ↔ JSON type mapping ───────────────
# Python          JSON
# dict      →     object  {}
# list/tuple →    array   []
# str       →     string  ""
# int/float →     number
# True/False →    true/false
# None      →     null

# ── Serialization: Python → JSON string ───────
data = {
    "name": "Alice",
    "age": 30,
    "scores": [95, 87, 92],
    "address": {
        "city": "New York",
        "zip": "10001"
    },
    "active": True,
    "phone": None
}

json_str = json.dumps(data)
print(json_str)

# Pretty print
pretty = json.dumps(data, indent=4, sort_keys=True)
print(pretty)

# ── Deserialization: JSON string → Python ─────
parsed = json.loads(json_str)
print(type(parsed))           # <class 'dict'>
print(parsed["name"])
print(parsed["scores"][1])

# ── File I/O ──────────────────────────────────
# Write to file
with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

# Read from file
with open("data.json", "r") as f:
    loaded = json.load(f)

print(loaded["address"]["city"])

# ── Handling non-serializable types ──────────
class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

event = {
    "title": "Meeting",
    "time": datetime(2025, 6, 15, 10, 30)
}

json_str = json.dumps(event, cls=DateTimeEncoder)
print(json_str)

# Or use default= parameter for simple cases
def custom_serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Not serializable: {type(obj)}")

print(json.dumps(event, default=custom_serializer))

# ── Parsing nested JSON ───────────────────────
api_response = '''
{
    "status": "success",
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "roles": ["admin", "user"]},
            {"id": 2, "name": "Bob",   "roles": ["user"]}
        ],
        "total": 2
    }
}
'''

response = json.loads(api_response)
users = response["data"]["users"]
for user in users:
    print(f"  {user['name']}: {', '.join(user['roles'])}")

# ── Merging JSON objects ──────────────────────
defaults = json.loads('{"theme": "dark", "lang": "en", "notifications": true}')
overrides = json.loads('{"lang": "fr", "font_size": 14}')

config = {**defaults, **overrides}
print(json.dumps(config, indent=2))

# ── Validating JSON structure ─────────────────
def safe_parse(json_string):
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e.msg} at line {e.lineno}, col {e.colno}")
        return None

safe_parse('{"valid": true}')
safe_parse('{invalid json}')

# ── Working with JSON Lines (.jsonl) ─────────
records = [
    {"id": 1, "value": "a"},
    {"id": 2, "value": "b"},
    {"id": 3, "value": "c"},
]

# Write JSON Lines
with open("data.jsonl", "w") as f:
    for record in records:
        f.write(json.dumps(record) + "\n")

# Read JSON Lines
with open("data.jsonl", "r") as f:
    for line in f:
        obj = json.loads(line.strip())
        print(obj)

# ── Cleanup ───────────────────────────────────
Path("data.json").unlink(missing_ok=True)
Path("data.jsonl").unlink(missing_ok=True)

from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

@app.route("/")
def home():
    # Increment visitor count in Redis
    count = r.incr("visitor_count")

    return f"Hello! This page has been visited {count} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
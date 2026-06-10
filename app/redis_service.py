import redis
import json

redis_client=redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def save_message(session_id,role,content):
    key=f"chat:{session_id}"
    message={"role":role,"content":content}
    redis_client.rpush(key,json.dumps(message))

def get_chat_history(session_id):
    key=f"chat:{session_id}"
    messages=redis_client.lrange(key,0,-1)
    return[
        json.loads(msg) for msg in messages
    ]
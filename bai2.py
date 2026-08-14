from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = "my_secret_key_secret_key_123"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token đã hết hạn.")
    except jwt.InvalidTokenError:
        raise ValueError("Token không hợp lệ.")
token = create_access_token(
    data={"sub": "student01@gmail.com", "user_id": 1, "role": "student"},
    expires_minutes=30,
)

print(token)
print(decode_access_token(token))
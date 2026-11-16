import hmac
import hashlib

key = b'secret_key'
message = b'hello'

signature = hmac.new(key, message, hashlib.sha256).hexdigest()

print("HMAC:", signature)

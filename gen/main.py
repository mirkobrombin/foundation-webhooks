"""Prints the signatures of the tests, made with the Python library."""

import base64
import hashlib
import hmac


def mac(secret, data):
    return hmac.new(secret, data, hashlib.sha256)


secret = base64.b64decode("MfKQ9r8GKYqrTwjUPD8ILPZIo2LaLaSw")
data = b'msg_p5jXN8AQM9LWM0D4loKWxJek.1614265330.{"test": 2432232314}'
print("standard", base64.b64encode(mac(secret, data).digest()).decode())
print("github", mac(b"It's a Secret to Everybody", b"Hello, World!").hexdigest())
print("stripe", mac(b"whsec_test", b'1700000000.{"id":1}').hexdigest())
print("slack", mac(b"8f742231b10e8888abcd99yyyzzz85a5", b"v0:1531420618:token=a&text=b").hexdigest())

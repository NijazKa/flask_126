import requests


# response = requests.delete(
#     "http://127.0.0.1:5000/markets/1",
# )
# print(response.status_code)
# print(response.json())

response = requests.get(
    "http://127.0.0.1:5000/markets/1",
    )
print(response.status_code)
print(response.json())


# response = requests.post(
#     "http://127.0.0.1:5000/markets",
#     json={"title": "new title 2", "description": "my first big beautiful title", "owner": "nijaz"},
# )

print(response.json())
print(response.status_code)

from app.client import FlockClient

client = FlockClient()

response = client.login()

print("Status Code:", response.status_code)
print("Final URL:", response.url)
print("Cookies:", client.client.cookies)
print("Response Body:")
print(response.text)
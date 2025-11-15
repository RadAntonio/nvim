import http.client
import json

# Create a connection to a host (example: jsonplaceholder)
conn = http.client.HTTPSConnection("jsonplaceholder.typicode.com")

# Send a GET request
conn.request("GET", "/posts/1")

# Get the response
response = conn.getresponse()
print("Status:", response.status)
print("Reason:", response.reason)

# Read and decode the response body
data = response.read().decode("utf-8")

# Try to parse as JSON
try:
    json_data = json.loads(data)  # type: ignore
    print(json.dumps(json_data, indent=4))
except json.JSONDecodeError:
    print("Response is not JSON:")
    print(data)

# Always close the connection
conn.close()

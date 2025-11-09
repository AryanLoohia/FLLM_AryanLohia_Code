"""Example script to use the Clickbait Detection API."""
import requests

# API endpoint
url = "http://localhost:8000/analyze"

# Example 1: Clickbait title
data1 = {
    "title": "You Won't Believe What Happened Next!",
    "content": ""  # Optional - can be empty
}

response = requests.post(url, json=data1)
result = response.json()

print("Example 1 - Clickbait:")
print(f"Title: {data1['title']}")
print(f"Score: {result['score']}")
print(f"Label: {result['label']}")
print(f"Explanation: {result['explanation']}")
print()

# Example 2: Clean title
data2 = {
    "title": "Scientists Discover New Breakthrough in Medicine",
    "content": ""
}

response = requests.post(url, json=data2)
result = response.json()

print("Example 2 - Clean:")
print(f"Title: {data2['title']}")
print(f"Score: {result['score']}")
print(f"Label: {result['label']}")
print(f"Explanation: {result['explanation']}")



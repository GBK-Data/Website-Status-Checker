import requests
import time

def check_website(url):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()
        response_time = round(end_time - start_time, 2)
        print("Website:", url)
        
        if response.status_code < 400:
            print(f"Online!")
            print(f"Status: {response.status_code}")
            print(f"Response: {response_time}s")
        else:
            print(f"Offline!")
            prinft(f"Time: {response_time}s")
        
    except requests.exceptions.RequestException: 
        print(f"Website: {url}")
        print("Error: Cannot Connect")
    print()

websites = [
    "https://google.com",
    "https://youtube.com",
    "https://github.com",
    "https://steam.com",
    "https://roblox.com",
    "https://linkedin.com",
]

for website in websites:
    check_website(website)
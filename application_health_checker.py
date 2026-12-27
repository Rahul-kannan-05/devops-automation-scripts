
import requests

url = input("Enter application URL: ")

try:
    response = requests.get(url, timeout=5)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Application is UP")
    else:
        print("Application is DOWN")

except requests.exceptions.RequestException:
    print("Application is DOWN")
    print("Unable to connect to the application")

import os
import json
import urllib.parse
import urllib.request
import urllib.error

API_KEY = os.getenv("FDC_API_KEY")

if not API_KEY:
    raise ValueError(
        "API key not found. Set FDC_API_KEY in PowerShell first."
    )

url = "https://api.nal.usda.gov/fdc/v1/foods/search"

params = {
    "api_key": API_KEY,
    "query": "pizza",
    "dataType": ["Survey (FNDDS)"],
    "pageSize": 5
}

query_string = urllib.parse.urlencode(params, doseq=True)
request_url = f"{url}?{query_string}"

try:
    request = urllib.request.Request(request_url)
    
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    print("\nUSDA API connection successful!")
    print("\nMatching foods:\n")

    for food in data.get("foods", []):
        print("Food:", food.get("description"))
        print("FDC ID:", food.get("fdcId"))
        print("Data type:", food.get("dataType"))
        print("-" * 40)

except urllib.error.HTTPError as error:
    print("USDA API error:", error.code)
    print(error.read().decode("utf-8"))

except Exception as error:
    print("Connection failed:", error)

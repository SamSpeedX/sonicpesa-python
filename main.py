import requests

api_key="Your API key"

def create_payment(phone, amount, name, email):
    url = "https://sonicpesa.com/api/payment/create"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    data = {
        "phone": phone,
        "amount": amount,
        "name": name,
        "email": email
    }

    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": str(e)}

# Example usage:
result = create_payment("255657779003", 5000, "Benjamini Omary", "mfano@gmail.com", )
print(result)

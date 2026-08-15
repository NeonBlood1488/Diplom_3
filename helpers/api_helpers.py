import requests
from helpers.data_generator import generate_random_email, generate_random_password, generate_random_name

API_BASE_URL = "https://stellarburgers.education-services.ru/api"
UI_BASE_URL = "https://stellarburgers.education-services.ru"

def create_user():
    email = generate_random_email()
    password = generate_random_password()
    name = generate_random_name()
    payload = {"email": email, "password": password, "name": name}
    resp = requests.post(f"{API_BASE_URL}/auth/register", json=payload)
    if resp.status_code == 200:
        data = resp.json()
        access_token = data.get("accessToken", "").replace("Bearer ", "")
        return {
            "email": email,
            "password": password,
            "name": name,
            "accessToken": access_token,
            "refreshToken": data.get("refreshToken")}
    else:
        raise Exception(f"Не удалось создать пользователя: {resp.text}")

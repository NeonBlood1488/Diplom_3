import requests
from helpers.data_generator import (generate_random_email,generate_random_password,generate_random_name,)

API_BASE_URL = "https://stellarburgers.education-services.ru/api"
UI_BASE_URL = "https://stellarburgers.education-services.ru"

def create_user():
    email = generate_random_email()
    password = generate_random_password()
    name = generate_random_name()
    payload = {"email": email, "password": password, "name": name}
    resp = requests.post(f"{API_BASE_URL}/auth/register", json=payload)
    if resp.status_code != 200:
        raise Exception(f"Не удалось создать пользователя: {resp.text}")
    data = resp.json()
    return {
        "email": email,
        "password": password,
        "name": name,
        "accessToken": data.get("accessToken", "").replace("Bearer ", ""),
        "refreshToken": data.get("refreshToken")}


def delete_user(access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    resp = requests.delete(f"{API_BASE_URL}/auth/user", headers=headers)
    if not resp.ok:  # статусы 200, 202 и т.п.
        raise Exception(f"Не удалось удалить пользователя: {resp.status_code} {resp.text}")

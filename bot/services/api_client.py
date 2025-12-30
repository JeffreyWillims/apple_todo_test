import aiohttp
import os
from typing import Optional, Dict, Any


class APIClient:
    def __init__(self):
        # В Docker это будет http://backend:8000/api/v1/
        # Локально это http://localhost:8000/api/v1/
        self.base_url = os.getenv("API_BASE_URL", "http://localhost:8000/api/v1/")

    async def _request(self, method: str, endpoint: str, data: dict = None, params: dict = None) -> Dict[str, Any]:
        async with aiohttp.ClientSession() as session:
            url = f"{self.base_url}{endpoint}"
            try:
                async with session.request(method, url, json=data, params=params) as response:
                    response.raise_for_status()
                    return await response.json()
            except aiohttp.ClientError as e:
                print(f"API Error: {e}")
                return {}

    async def get_tasks(self, user_telegram_id: int) -> list:
        # Эмуляция авторизации: передаем ID как query param или header
        # Для тестового упростим: фильтруем по юзеру (нужна доработка на бэке для Auth)
        return await self._request("GET", "tasks/", params={"telegram_id": user_telegram_id})

    async def create_task(self, user_telegram_id: int, title: str, category_id: str = None) -> dict:
        payload = {
            "title": title,
            "telegram_id": user_telegram_id  # Временный хак для привязки
        }
        if category_id:
            payload["category"] = category_id

        return await self._request("POST", "tasks/", data=payload)

    async def get_categories(self, user_telegram_id: int) -> list:
        return await self._request("GET", "categories/", params={"telegram_id": user_telegram_id})
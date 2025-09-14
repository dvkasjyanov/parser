from loguru import logger
import requests
from typing import Optional, Dict, Any
from utils.config import Config
import time
import re


class NeuralClient:
    def __init__(self, config: Config, api_key: str = None, base_url: str = None, model_name: str = None):
        self.config = config
        self.api_key = api_key if api_key else self.config.nn_api_key
        self.base_url = base_url if base_url else self.config.nn_base_url
        self.model_name = model_name if model_name else self.config.nn_model_name
        
    def get_match_score(self, cv: str, vacancy: str) -> float:
        prompt = "Ты профессиональный HR с огромным опытом работы."
        text = (
            f"Есть вакансия: {vacancy}, есть резюме: {cv}. "
            "Оцени, насколько резюме подходит к вакансии, по шкале от 0 до 1. "
            "0 означает совсем не подходит, 1 означает полностью подходит. "
            "Ответ верни в следующей форме: match_score=число. Никаких других "
            "комментариев и лишней информации, пожалуйста."
        )
        ans = self.send_request([
            {"role": "system", "content": prompt},
            {"role": "user", "content": text}
        ])
    
        if not ans or 'message' not in ans:
            return 0.0

        match = re.search(r'match_score=([0-1](?:\.\d+)?)', ans['message']['content'])
        return float(match.group(1)) if match else 0.0

    def send_request(self, messages: Dict[str, str]) -> Optional[Dict[str, Any]]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model_name,
            "messages": messages,
            "temperature": 0.5,
            "max_tokens": 500,
        }

        attempts = 0
        while attempts < 3:
            attempts += 1
            response = requests.post(
                f"https://ai-api.vesna-tech.ru/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )

            if response.status_code == 200:
                return response.json()
            elif response.status_code == 429:
                logger.warning("Rate limit exceeded, retrying...")
                time.sleep(2 ** attempts)
            else:
                logger.warning(f"Ошибка нейросети: {response.status_code}")
                return None


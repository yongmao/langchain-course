import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")
BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
API_KEY = os.getenv("LLM_API_KEY", "")
MODEL = os.getenv("LLM_MODEL", "gpt-5-nano")

if not API_KEY or API_KEY == "sk-xxx":
    sys.exit("❌ 还没配置 API Key：请先复制 .env.example 为 .env，填入 LLM_API_KEY")


def main():
    print("Hello from langchain-course!")
    print(os.environ.get("LLM_API_KEY"))


if __name__ == "__main__":
    main()

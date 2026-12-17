import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")
BASE_URL = os.getenv("GLM_BASE_URL", "https://api.openai.com/v1")
API_KEY = os.getenv("GLM_API_KEY", "")
MODEL = os.getenv("GLM_MODEL", "gpt-5-nano")

if not API_KEY or API_KEY == "sk-xxx":
    sys.exit("❌ 还没配置 API Key：请先复制 .env.example 为 .env，填入 LLM_API_KEY")


def main():
    print("Hello from langchain-course!")

    information = """
    Elon Reeve Musk FRS (/ˈiːlɒn/ EE-lon; born June 28, 1971) is a businessman, known for his leadership of Tesla, SpaceX, X (formerly Twitter), and the Department of Government Efficiency (DOGE). Musk has been the wealthiest person in the world since 2021; as of May 2025, Forbes estimates his net worth to be US$424.7 billion.

Born to a wealthy family in Pretoria, South Africa, Musk emigrated in 1989 to Canada. He received bachelor's degrees from the University of Pennsylvania in 1997 before moving to California, United States, to pursue business ventures. In 1995, Musk co-founded the software company Zip2. Following its sale in 1999, he co-founded X.com, an online payment company that later merged to form PayPal, which was acquired by eBay in 2002. That year, Musk also became an American citizen.

In 2002, Musk founded the space technology company SpaceX, becoming its CEO and chief engineer; the company has since led innovations in reusable rockets and commercial spaceflight. Musk joined the automaker Tesla as an early investor in 2004 and became its CEO and product architect in 2008; it has since become a leader in electric vehicles. In 2015, he co-founded OpenAI to advance artificial intelligence (AI) research but later left; growing discontent with the organization's direction and their leadership in the AI boom in the 2020s led him to establish xAI. In 2022, he acquired the social network Twitter, implementing significant changes and rebranding it as X in 2023. His other businesses include the neurotechnology company Neuralink, which he co-founded in 2016, and the tunneling company the Boring Company, which he founded in 2017.

Musk was the largest donor in the 2024 U.S. presidential election, and is a supporter of global far-right figures, causes, and political parties. In early 2025, he served as senior advisor to United States president Donald Trump and as the de facto head of DOGE. After a public feud with Trump, Musk left the Trump administration and announced he was creating his own political party, the America Party.

Musk's political activities, views, and statements have made him a polarizing figure, especially following the COVID-19 pandemic. He has been criticized for making unscientific and misleading statements, including COVID-19 misinformation and promoting conspiracy theories, and affirming antisemitic, racist, and transphobic comments. His acquisition of Twitter was controversial due to a subsequent increase in hate speech and the spread of misinformation on the service. His role in the second Trump administration attracted public backlash, particularly in response to DOGE.
    """

    print(information)

    summary_template = """
    Given the information {information} about a person, I want you to create:
    
    1. A short summary.
    2. Two interesting facts about them.
    3. 中文简短总结
    
    """

    summary_prompt_template = ChatPromptTemplate.from_template(summary_template)

    # ---------- ChatOpenAI 是模型无关的：换 .env 就能换 DeepSeek/通义/GLM ----------
    llm_glm = ChatOpenAI(model=MODEL, api_key=API_KEY, base_url=BASE_URL, temperature=0)

    # LCEL
    summary_chain = summary_prompt_template | llm_glm

    summary = summary_chain.invoke({"information": information})
    print(summary.content)
    print("\n")


if __name__ == "__main__":
    main()

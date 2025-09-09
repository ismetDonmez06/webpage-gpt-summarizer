import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("Please set your OPENAI_API_KEY in a .env file")

client = OpenAI(api_key=api_key)

# Simple Website class
class Website:
    def __init__(self, url):
        self.url = url
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.content, "html.parser")

        self.title = soup.title.string if soup.title else "No title"
        if soup.body:
            for tag in soup.body(["script", "style"]):
                tag.decompose()
            self.text = soup.body.get_text(" ", strip=True)
        else:
            self.text = ""

# Summarize function
def summarize(url: str) -> str:
    site = Website(url)
    system_prompt = "You are an assistant that summarizes websites. Ignore navigation text. Respond in markdown."
    user_prompt = f"Website title: {site.title}\n\nContents:\n{site.text}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    )
    return response.choices[0].message.content

# Example usage
if __name__ == "__main__":
    url = "https://www.ismetdonmez.net"
    print(summarize(url))

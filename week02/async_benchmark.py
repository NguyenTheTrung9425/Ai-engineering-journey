import asyncio, os, time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"
PROMPTS = [
    "Giải thích RAG trong 1 câu.",
    "Giải thích AI Agent trong 1 câu.",
    "Giải thích MCP (Model Context Protocol) trong 1 câu.",
]

def run_sync():
    start = time.perf_counter()
    for p in PROMPTS:
        response = client.models.generate_content(
        model=MODEL,
        contents=(p)
        )
    print(f" Chạy tuần tự (Sync): {time.perf_counter() - start:.2f} second")



async def ask_one(promt: str):
    responses = await client.aio.models.generate_content(model = MODEL, contents=promt)
    return responses.text

async def run_async():
    start = time.perf_counter()
    tasks = [ask_one(p) for p in PROMPTS]
    results = await asyncio.gather(*tasks)
    print(f"⚡ Chạy song song (Async): {time.perf_counter() - start:.2f} giây")



if __name__ == "__main__":
    run_sync()
    asyncio.run(run_async())
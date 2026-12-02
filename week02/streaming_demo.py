import os, time
from google import genai
from dotenv import load_dotenv
from httpx import stream

load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

def stream_answer(promt: str):
    start_time = time.perf_counter()
    first_token_time = None
    last_usage = None
    stream  = client.models.generate_content_stream(
        model=MODEL,
        contents=promt
    )
    
    for chunk in stream:
        if first_token_time is None:
            first_token_time = time.perf_counter() - start_time
        if chunk.text:
            print(chunk.text, end="", flush=True)
        if chunk.usage_metadata is not None:
            last_usage = chunk.usage_metadata

    total_time = time.perf_counter() - start_time
    print("\n\n--- Thống kê hiệu năng ---")
    print(f"Thời gian tổng cộng: {total_time:.2f} giây")
    print(f"TTFT (chữ đầu tiên): {first_token_time:.2f} giây")

  
    if last_usage is not None:
        print(f"Sử dụng tài nguyên:")
        print(f"  - Input tokens: {last_usage.prompt_token_count}")
        print(f"  - Output tokens: {last_usage.candidates_token_count}")



if __name__ == "__main__":
    stream_answer("Giải thích cơ chế Attention trong Transformer dễ hiểu cho sinh viên năm 3.")
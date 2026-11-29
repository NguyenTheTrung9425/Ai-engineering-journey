import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

class CandidateProfile(BaseModel):
    name: str
    major: str
    skills: list[str]
    target_job: str
    expected_salary: str | None = None


def parse_resume(resume_text: str) -> CandidateProfile:
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Trích xuất thông tin ứng viên từ đoạn văn sau:\n{resume_text}",
        config={"response_mime_type": "application/json", "response_schema": CandidateProfile}
        )
    return response.parsed

if __name__ == "__main__":
    sample_cv = (
        "Chào anh chị, em là Nguyễn Thế Trung, sinh viên năm 3 ngành AI. "
        "Em biết Python, FastAPI, SQLite và pytest. "
        "Em muốn ứng tuyển vị trí Intern AI Engineer."
    )
    profile = parse_resume(sample_cv)
    print("Name:", profile.name)
    print("Skill:", profile.skills)
    print("Salary:", profile.expected_salary)
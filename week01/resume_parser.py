import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"


class CVEvaluation(BaseModel):
    name: str
    match_skills: list[str]
    miss_skills: list[str]
    match_score: int = Field(ge=0, le=100, description ="Điểm phù hợp của CV với JD từ 0 đến 100" )
    reason: str




def evaluate_cv(resume_text: str, jd_text: str) -> CVEvaluation:
    response = client.models.generate_content(
        model=MODEL,
        contents=(
    "Bạn là chuyên gia tuyển dụng AI. Hãy so sánh CV với JD bên dưới, "
    "chấm điểm phù hợp và liệt kê kỹ năng ứng viên còn thiếu.\n\n"
    f"=== CV ỨNG VIÊN ===\n{resume_text}\n\n"
    f"=== MÔ TẢ CÔNG VIỆC (JD) ===\n{jd_text}"
),
        config={"response_mime_type": "application/json",
                 "response_schema": CVEvaluation}
        )
    return response.parsed

if __name__ == "__main__":
    sample_cv = (
        "Chào anh chị, em là Nguyễn Thế Trung, sinh viên năm 3 ngành AI. "
        "Em biết Python, FastAPI, SQLite và pytest. "
        "Em muốn ứng tuyển vị trí Intern AI Engineer."
    )
    sample_jd = (
    "Tuyển Intern AI Engineer. Yêu cầu: Python, FastAPI, SQL, Docker, "
    "biết RAG và LangChain/LangGraph. Ưu tiên có sản phẩm thực tế trên GitHub."
)
    profile = evaluate_cv(sample_cv, sample_jd)
    print("Name:", profile.name)
    print("Skill:", profile.match_skills)
    print("Miss_skill:", profile.miss_skills)
    print("Score", profile.match_score)
    print("Reason:", profile.reason)

    
    
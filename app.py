from typing import Any, Dict
from fastapi import FastAPI, Form, UploadFile

from pdf_color_extractor import analyze_resume_format, analyze_resume_vs_job, extract_text_with_highlight

app = FastAPI()

@app.post("/btn4_resume_JD")
async def btn4(resume: UploadFile,resume2: UploadFile, JD: str = Form(...)) -> Dict[str, Any]:
    """
    Endpoint to analyze resume vs JD
    Returns invisible text + final scores
    """
    # 1️⃣ Extract text with visibility info
    df = extract_text_with_highlight(resume)

    # 2️⃣ Compute final scores
    final_score_visible, final_score_invisible = analyze_resume_vs_job(df, JD)
    ATS_score = analyze_resume_format(resume2)

        # Convert numpy types to native Python float
    final_score_visible = float(final_score_visible)
    final_score_invisible = float(final_score_invisible)

    # 3️⃣ Get invisible text
    invisible_text = ", ".join(df[df["Visible"] == False]["Text"].tolist())

    return {
        "invisible_text": invisible_text,
        "final_score_visible": final_score_visible,
        "final_score_invisible": final_score_invisible,
        "ATS Score" : ATS_score
    }

@app.post('/')
def Welcome():
    return {
        'Geerting':'Welcome'
    }
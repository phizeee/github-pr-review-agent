import os
import re

from fastapi import APIRouter
from openai import OpenAI
from app.models.schemas import ReviewRequest, ReviewResponse, AgentStep

router = APIRouter()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_files(diff_text: str):
    matches = re.findall(r"diff --git a/(.*?) b/", diff_text)
    return matches


def detect_risks(diff_text: str):
    risks = []

    checks = {
        "print(": "Debug print statement found",
        "eval(": "Use of eval detected",
        "exec(": "Use of exec detected",
        "password": "Possible hardcoded password found",
        "secret": "Possible hardcoded secret found",
        "api_key": "Possible hardcoded API key found",
    }

    lowered = diff_text.lower()

    for pattern, message in checks.items():
        if pattern.lower() in lowered:
            risks.append(message)

    if not risks:
        risks.append("No obvious risks detected")

    return risks


def get_risk_level(risks: list[str]):
    if any("eval" in risk.lower() or "exec" in risk.lower() or "secret" in risk.lower() for risk in risks):
        return "high"
    if any("print" in risk.lower() or "password" in risk.lower() or "api key" in risk.lower() for risk in risks):
        return "medium"
    return "low"


def suggest_tests(diff_text: str):
    suggestions = []

    lowered = diff_text.lower()

    if "login" in lowered or "auth" in lowered:
        suggestions.append("Add authentication tests")

    if "api" in lowered or "route" in lowered:
        suggestions.append("Add API endpoint tests")

    if "db" in lowered or "database" in lowered:
        suggestions.append("Add database integration tests")

    if "if" in lowered or "else" in lowered:
        suggestions.append("Add edge case tests")

    if not suggestions:
        suggestions.append("Add general unit tests")

    return suggestions


def build_fallback_summary(files_changed, risks, test_suggestions):
    files_text = ", ".join(files_changed) if files_changed else "no detected files"
    risks_text = ", ".join(risks[:2]) if risks else "no major obvious risks"
    tests_text = ", ".join(test_suggestions[:2]) if test_suggestions else "general unit tests"

    return (
        f"This diff touches {files_text}. "
        f"Initial rule based analysis found {risks_text}. "
        f"Recommended next checks include {tests_text}."
    )


def ai_review(diff_text: str, files_changed: list[str], risks: list[str], test_suggestions: list[str]):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return build_fallback_summary(files_changed, risks, test_suggestions), False

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a senior software engineer reviewing a pull request. "
                        "Write a short, practical summary in 2 to 4 sentences. "
                        "Focus on what changed, likely risks, and what should be tested."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Review this code diff:\n\n{diff_text}",
                },
            ],
            temperature=0.3,
        )

        summary = response.choices[0].message.content.strip()
        return summary, True

    except Exception:
        return build_fallback_summary(files_changed, risks, test_suggestions), False


@router.post("/review/", response_model=ReviewResponse)
def review_code(request: ReviewRequest):
    diff_text = request.diff_text or ""

    files_changed = extract_files(diff_text)
    risks = detect_risks(diff_text)
    risk_level = get_risk_level(risks)
    test_suggestions = suggest_tests(diff_text)
    summary, ai_used = ai_review(diff_text, files_changed, risks, test_suggestions)

    agent_steps = [
        AgentStep(name="input_received", status="completed"),
        AgentStep(name="files_extracted", status="completed"),
        AgentStep(name="risk_analysis", status="completed"),
        AgentStep(name="test_suggestions_generated", status="completed"),
        AgentStep(
            name="ai_review_generated",
            status="completed" if ai_used else "fallback_used",
        ),
    ]

    return ReviewResponse(
        summary=summary,
        risk_level=risk_level,
        risks=risks,
        test_suggestions=test_suggestions,
        files_changed=files_changed,
        agent_steps=agent_steps,
        review_source="ai" if ai_used else "fallback",
    )
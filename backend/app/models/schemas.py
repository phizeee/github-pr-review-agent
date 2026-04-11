from typing import List, Optional, Literal
from pydantic import BaseModel

class AgentStep(BaseModel):
    name: str
    status: str

class ReviewRequest(BaseModel):
    pr_url: Optional[str] = None
    diff_text: Optional[str] = None

class ReviewResponse(BaseModel):
    summary: str
    risk_level: Literal["low", "medium", "high"]
    risks: List[str]
    test_suggestions: List[str]
    files_changed: List[str]
    agent_steps: List[AgentStep]
    review_source: str
from typing import TypedDict


class ResearchTask(TypedDict):
    id: str
    goal: str
    context: str
    expected_decision: str

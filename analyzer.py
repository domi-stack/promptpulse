"""Core prompt analysis logic."""

from dataclasses import dataclass, field
from typing import List, Optional

from .analyzers.clarity import ClarityAnalyzer
from .analyzers.specificity import SpecificityAnalyzer
from .analyzers.format import FormatAnalyzer
from .analyzers.audience import AudienceAnalyzer
from .analyzers.constraints import ConstraintsAnalyzer
from .analyzers.actionability import ActionabilityAnalyzer


@dataclass
class AnalysisResult:
    prompt: str
    score: int
    grade: str
    issues: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)
    breakdown: dict = field(default_factory=dict)

    @property
    def passed(self) -> bool:
        return self.score >= 70

    def __str__(self) -> str:
        lines = [
            f"Score: {self.score}/100 ({self.grade})",
            f"Issues: {len(self.issues)}",
        ]
        return "\n".join(lines)


@dataclass
class ImprovedPrompt:
    original: str
    prompt: str
    score: int
    original_score: int

    @property
    def improvement(self) -> int:
        return self.score - self.original_score


_ANALYZERS = [
    ("clarity", ClarityAnalyzer(), 0.25),
    ("specificity", SpecificityAnalyzer(), 0.20),
    ("output_format", FormatAnalyzer(), 0.15),
    ("audience", AudienceAnalyzer(), 0.15),
    ("constraints", ConstraintsAnalyzer(), 0.15),
    ("actionability", ActionabilityAnalyzer(), 0.10),
]


def _score_to_grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 50:
        return "D"
    return "F"


def analyze(prompt: str) -> AnalysisResult:
    """Analyze a prompt and return a scored result."""
    issues: List[str] = []
    suggestions: List[str] = []
    breakdown: dict = {}
    weighted_score = 0.0

    for name, analyzer, weight in _ANALYZERS:
        result = analyzer.run(prompt)
        breakdown[name] = result.score
        weighted_score += result.score * weight
        issues.extend(result.issues)
        suggestions.extend(result.suggestions)

    final_score = round(weighted_score)
    return AnalysisResult(
        prompt=prompt,
        score=final_score,
        grade=_score_to_grade(final_score),
        issues=issues,
        suggestions=suggestions,
        breakdown=breakdown,
    )


def improve(prompt: str, model: Optional[str] = None) -> ImprovedPrompt:
    """Analyze and return an improved version of the prompt."""
    original_result = analyze(prompt)

    # Build improvement hints from the analysis
    hints = "\n".join(f"- {s}" for s in original_result.suggestions)
    improved_text = _apply_heuristic_improvements(prompt, original_result)

    improved_result = analyze(improved_text)

    return ImprovedPrompt(
        original=prompt,
        prompt=improved_text,
        score=improved_result.score,
        original_score=original_result.score,
    )


def _apply_heuristic_improvements(prompt: str, result: AnalysisResult) -> str:
    """Apply rule-based improvements when no LLM is configured."""
    improved = prompt.strip()

    if result.breakdown.get("audience", 100) < 60:
        improved += " Address a technical audience."
    if result.breakdown.get("output_format", 100) < 60:
        improved += " Return the result as a structured list."
    if result.breakdown.get("constraints", 100) < 60:
        improved += " Keep the answer concise and under 200 words."

    return improved

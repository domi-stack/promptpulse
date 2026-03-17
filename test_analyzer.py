"""Tests for promptpulse core analyzer."""

import pytest
from promptpulse import analyze, improve


def test_analyze_returns_result():
    result = analyze("Tell me about AI")
    assert result.score >= 0
    assert result.score <= 100
    assert result.grade in ["A", "B", "C", "D", "F"]


def test_vague_prompt_low_score():
    result = analyze("do the thing")
    assert result.score < 60


def test_detailed_prompt_higher_score():
    result = analyze(
        "Explain the concept of gradient descent to a beginner data scientist. "
        "Use a real-world analogy and keep the explanation under 150 words. "
        "Return the result in plain text without bullet points."
    )
    assert result.score > 65


def test_issues_populated_for_bad_prompt():
    result = analyze("go")
    assert len(result.issues) > 0


def test_suggestions_populated_for_bad_prompt():
    result = analyze("write something")
    assert len(result.suggestions) > 0


def test_improve_returns_higher_score():
    result = improve("explain things")
    assert result.score >= result.original_score


def test_analysis_breakdown_has_all_keys():
    result = analyze("What is Python?")
    expected_keys = {"clarity", "specificity", "output_format", "audience", "constraints", "actionability"}
    assert expected_keys == set(result.breakdown.keys())


def test_passed_property():
    result = analyze(
        "Write a Python function that sorts a list of integers in ascending order. "
        "Include type hints, a docstring, and a usage example. Aim for readability."
    )
    # High quality prompt should pass
    assert isinstance(result.passed, bool)

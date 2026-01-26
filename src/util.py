# src/utils.py
import re


def clean_text(text: str) -> str:
    """여러 줄/공백 정리"""
    return re.sub(r"\s+", " ", text).strip()
import json
import re
from typing import Dict, Any


def normalize_response(vertex_output: str) -> Dict[str, Any]:
    """
    Parse and normalize Vertex AI response into consistent JSON structure.
    
    Args:
        vertex_output: Raw text response from Vertex AI
        
    Returns:
        Normalized dictionary matching AnalyzeResponse structure
    """
    # Try to extract JSON from the response (AI might wrap it in markdown)
    json_text = vertex_output.strip()
    
    # Remove markdown code blocks if present
    json_text = re.sub(r'```json\s*', '', json_text)
    json_text = re.sub(r'```\s*', '', json_text)
    json_text = json_text.strip()
    
    try:
        parsed = json.loads(json_text)
    except json.JSONDecodeError:
        # If JSON parsing fails, return empty structure
        return {
            "translation": "",
            "words": [],
            "grammar": "",
            "kanji": [],
            "politeness": "unknown"
        }
    
    # Normalize to ensure consistent structure
    normalized = {
        "translation": parsed.get("translation", ""),
        "words": _normalize_words(parsed.get("words", [])),
        "grammar": parsed.get("grammar", ""),
        "kanji": _normalize_kanji(parsed.get("kanji", [])),
        "politeness": parsed.get("politeness", "unknown")
    }
    
    return normalized


def _normalize_words(words: list) -> list:
    """Normalize words list to ensure consistent structure."""
    normalized_words = []
    for word in words:
        if isinstance(word, dict):
            normalized_words.append({
                "word": word.get("word", ""),
                "reading": word.get("reading"),
                "meaning": word.get("meaning", ""),
                "type": word.get("type")
            })
    return normalized_words


def _normalize_kanji(kanji: list) -> list:
    """Normalize kanji list to ensure consistent structure."""
    normalized_kanji = []
    for k in kanji:
        if isinstance(k, dict):
            normalized_kanji.append({
                "kanji": k.get("kanji", ""),
                "meaning": k.get("meaning", ""),
                "onyomi": k.get("onyomi"),
                "kunyomi": k.get("kunyomi")
            })
    return normalized_kanji


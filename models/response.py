from pydantic import BaseModel
from typing import List, Optional


class WordItem(BaseModel):
    word: str
    reading: Optional[str] = None
    meaning: str
    type: Optional[str] = None


class KanjiItem(BaseModel):
    kanji: str
    meaning: str
    onyomi: Optional[str] = None
    kunyomi: Optional[str] = None


class AnalyzeResponse(BaseModel):
    translation: str
    words: List[WordItem]
    grammar: str
    kanji: List[KanjiItem]
    politeness: str


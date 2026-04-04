# -*- coding: utf-8 -*-
from langdetect import detect, LangDetectException

LANG_MAP = {
    'zh-cn': 'en',
    'zh-tw': 'en',
    'en': 'zh',
}

def detect_language(text):
    """Detect language and return target language for translation."""
    try:
        detected = detect(text)
        return LANG_MAP.get(detected, 'zh')
    except LangDetectException:
        return 'zh'

def translate(text, target_lang, config):
    return text

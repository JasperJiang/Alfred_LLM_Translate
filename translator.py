# -*- coding: utf-8 -*-
import requests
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

TRANSLATION_PROMPT = """你是一个翻译专家。请将以下内容翻译成{target_lang}。

原文：{text}

只输出翻译结果，不要其他解释。"""

def translate(text, target_lang, config):
    """Translate text to target language using LLM API."""
    target_map = {'en': 'English', 'zh': '中文'}
    prompt = TRANSLATION_PROMPT.format(
        target_lang=target_map.get(target_lang, '中文'),
        text=text
    )

    response = requests.post(
        f"{config['api_base']}/chat/completions",
        headers={
            "Authorization": f"Bearer {config['api_key']}",
            "Content-Type": "application/json"
        },
        json={
            "model": config['model'],
            "messages": [{"role": "user", "content": prompt}]
        },
        timeout=30
    )
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content'].strip()

# -*- coding: utf-8 -*-
import re
import requests
from langdetect import detect, LangDetectException


class TranslationError(Exception):
    pass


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

只输出翻译结果，不要其他解释。
如果输入的是单词，请同时输出该单词所有可能的含义（包括词性和中文释义），格式在一行内，例如：n. 单词；v. 说；n. 消息"""

def translate(text, target_lang, config):
    """Translate text to target language using LLM API."""
    required_keys = ['api_base', 'api_key', 'model']
    for key in required_keys:
        if key not in config:
            raise TranslationError(f"Missing required config key: {key}")

    target_map = {'en': 'English', 'zh': '中文'}
    prompt = TRANSLATION_PROMPT.format(
        target_lang=target_map.get(target_lang, '中文'),
        text=text
    )

    try:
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
        result = response.json()
        if 'choices' not in result or len(result['choices']) == 0:
            raise TranslationError("Invalid API response: no choices")
        content = result['choices'][0].get('message', {}).get('content', '')
        if not content:
            raise TranslationError("Invalid API response: empty content")
        # Remove thinking tags like <think> and </>
        content = re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL).strip()
        return content
    except requests.RequestException as e:
        raise TranslationError(f"API request failed: {e}")

# -*- coding: utf-8 -*-
import re
from openai import OpenAI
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


TRANSLATION_PROMPT = """你是一个专业的翻译助手。请将下面的内容翻译成{target_lang}。

原文：{text}

请直接给出翻译结果，不要思考过程，不要解释，直接输出翻译后的内容。"""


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
        client = OpenAI(
            api_key=config['api_key'],
            base_url=config['api_base']
        )
        response = client.chat.completions.create(
            model=config['model'],
            messages=[{"role": "user", "content": prompt}],
            timeout=30
        )

        if not response.choices or len(response.choices) == 0:
            raise TranslationError("Invalid API response: no choices")

        content = response.choices[0].message.content
        if not content:
            raise TranslationError("Invalid API response: empty content")

        # Remove thinking tags like <think> and </>
        content = re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL).strip()
        return content
    except Exception as e:
        raise TranslationError(f"API request failed: {e}")
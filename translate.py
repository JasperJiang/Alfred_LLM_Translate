#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import sys
import os

# Add script directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from translator import detect_language, translate, TranslationError
from config_loader import load_config
from json_storage import save_translation


def output_json(items):
    """Output Alfred JSON format."""
    print(json.dumps({"items": items}, ensure_ascii=False, indent=2))


def main():
    query = sys.argv[1].strip() if len(sys.argv) > 1 else ''

    if not query:
        output_json([{
            "title": "请输入要翻译的内容",
            "subtitle": "在 Alfred 输入框输入文字后回车",
            "valid": False
        }])
        return

    config = load_config()
    if config is None:
        output_json([{
            "title": "⚠️ 需要配置 API",
            "subtitle": "请在 Alfred Workflow 设置中配置环境变量",
            "valid": False
        }])
        return

    try:
        target_lang = detect_language(query)
        translated = translate(query, target_lang, config)

        # First item: translated text - Enter to copy
        output_json([
            {
                "title": translated,
                "subtitle": f"原文: {query[:50]}{'...' if len(query) > 50 else ''} | Enter: 复制到剪贴板",
                "arg": translated,
                "valid": True
            },
            {
                "title": "📄 保存到文件",
                "subtitle": f"保存原文和译文到 JSON 文件",
                "arg": f"{query}|{translated}",
                "valid": True
            }
        ])

    except TranslationError as e:
        output_json([{
            "title": "翻译错误",
            "subtitle": str(e),
            "valid": False
        }])
    except Exception as e:
        output_json([{
            "title": "错误",
            "subtitle": str(e),
            "valid": False
        }])


if __name__ == '__main__':
    main()

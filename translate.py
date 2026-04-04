# -*- coding: utf-8 -*-
from workflow import Workflow3
from translator import detect_language, translate, TranslationError
from config_loader import load_config

def main(wf):
    query = wf.args[0].strip() if wf.args else ''

    if not query:
        wf.send_feedback()
        return

    try:
        config = load_config()
    except Exception as e:
        wf.add_item('Error', f'Failed to load config: {e}', valid=False)
        wf.send_feedback()
        return

    try:
        target_lang = detect_language(query)
        translated = translate(query, target_lang, config)

        # First item: translated text (Enter copies to clipboard)
        wf.add_item(
            title=translated,
            subtitle='Enter: 复制 | Ctrl+Enter: 保存到文件',
            arg=translated,
            valid=True
        )
        # Second item: save to file (requires Alfred post-action configuration)
        wf.add_item(
            title='保存到文件',
            subtitle=f'原文: {query[:50]}...' if len(query) > 50 else f'原文: {query}',
            arg=f'{query}|{translated}',
            valid=True
        )
    except TranslationError as e:
        wf.add_item('翻译错误', str(e), valid=False)
    except Exception as e:
        wf.add_item('Error', str(e), valid=False)

    wf.send_feedback()

if __name__ == '__main__':
    wf = Workflow3()
    wf.run(main)

# -*- coding: utf-8 -*-
import sys
from workflow import Workflow3
from translator import detect_language, translate
from config_loader import load_config
from json_storage import save_translation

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

        wf.add_item(
            title=translated,
            subtitle='Enter: 保存到JSON | Ctrl+Enter: 复制到剪贴板',
            arg=f'{query}|{translated}',
            valid=True
        )
        wf.add_item(
            title='复制到剪贴板',
            subtitle=translated,
            arg=translated,
            valid=True
        )
    except Exception as e:
        wf.add_item('Error', str(e), valid=False)

    wf.send_feedback()

if __name__ == '__main__':
    wf = Workflow3()
    wf.run(main)

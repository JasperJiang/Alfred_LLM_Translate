# -*- coding: utf-8 -*-
import json
import os
from datetime import datetime

def save_translation(original, translated, output_dir):
    """Save translation record to JSON file."""
    output_dir = os.path.expanduser(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    date_str = datetime.now().strftime('%Y-%m-%d')
    file_path = os.path.join(output_dir, f'{date_str}.json')

    record = {
        'original': original,
        'translated': translated,
        'timestamp': datetime.now().isoformat()
    }

    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = []

    data.append(record)

    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return file_path

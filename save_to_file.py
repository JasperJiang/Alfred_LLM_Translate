#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Save translation to JSON file. Called by Alfred Run Script action."""
import sys
import json
import os
from datetime import datetime


def save_translation(original, translated, output_dir):
    """Save translation record to date-named JSON file."""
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


def main():
    if len(sys.argv) < 2:
        print('No argument provided')
        return

    arg = sys.argv[1]

    if '|' not in arg:
        print('Invalid format')
        return

    original, translated = arg.split('|', 1)

    # Get output directory from environment variable or use default
    output_dir = os.environ.get('LLMT_JSON_OUTPUT_DIR', '~/Documents/Translations')

    try:
        saved_path = save_translation(original.strip(), translated.strip(), output_dir)
        print(f'Saved to: {saved_path}')
    except Exception as e:
        print(f'Error: {e}')


if __name__ == '__main__':
    main()

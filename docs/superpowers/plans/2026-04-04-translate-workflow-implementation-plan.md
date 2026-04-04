# LLM Translate Workflow Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an Alfred Workflow Python script that translates text using LLM API with automatic language detection.

**Architecture:** Python script using deanishe/alfred-workflow library, calls OpenAI-compatible API for translation, outputs results as Alfred list items with save-to-JSON and copy-to-clipboard actions.

**Tech Stack:** Python 3, Alfred Workflow 3, langdetect, requests

---

## File Structure

```
Alfred_LLMTranslate/
├── translate.py              # Main entry point, Alfred script filter
├── translator.py              # Translation logic, API call, language detection
├── config_loader.py           # config.json loading
├── json_storage.py            # JSON file read/write
├── config.json.example        # Example config with dummy values
└── workflow/                  # Alfred Workflow library (copied from deanishe/alfred-workflow)
```

---

## Task 1: Project Setup

**Files:**
- Create: `config.json.example`
- Create: `translate.py` (stub)
- Create: `translator.py` (stub)
- Create: `config_loader.py` (stub)
- Create: `json_storage.py` (stub)

- [ ] **Step 1: Create config.json.example**

```json
{
  "api_base": "https://api.example.com/v1",
  "api_key": "your-api-key",
  "model": "gpt-4o-mini",
  "json_output_dir": "~/Documents/Translations"
}
```

- [ ] **Step 2: Create config_loader.py**

```python
# -*- coding: utf-8 -*-
import json
import os

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)
```

- [ ] **Step 3: Create translator.py stub**

```python
# -*- coding: utf-8 -*-
def detect_language(text):
    return 'en'

def translate(text, target_lang, config):
    return text
```

- [ ] **Step 4: Create json_storage.py stub**

```python
# -*- coding: utf-8 -*-
from datetime import datetime

def save_translation(original, translated, output_dir):
    pass
```

- [ ] **Step 5: Create translate.py stub**

```python
# -*- coding: utf-8 -*-
import sys
from workflow import Workflow3

def main(wf):
    query = wf.args[0] if wf.args else ''
    wf.send_feedback()

if __name__ == '__main__':
    wf = Workflow3()
    wf.run(main)
```

- [ ] **Step 6: Commit**

```bash
git init && git add -A && git commit -m "feat: initial project setup with stubs"
```

---

## Task 2: Implement Language Detection

**Files:**
- Modify: `translator.py`

- [ ] **Step 1: Add langdetect to translator.py**

```python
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
```

- [ ] **Step 2: Test language detection**

Run: `python3 -c "from translator import detect_language; print(detect_language('hello')); print(detect_language('你好')); print(detect_language('こんにちは'))"`
Expected: `en`, `zh`, `zh`

- [ ] **Step 3: Commit**

```bash
git add translator.py && git commit -m "feat: add language detection with langdetect"
```

---

## Task 3: Implement API Translation

**Files:**
- Modify: `translator.py`

- [ ] **Step 1: Implement translate function**

```python
# -*- coding: utf-8 -*-
import requests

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
```

- [ ] **Step 2: Test (requires valid config)**

Create `config.json` with your API credentials, then:
Run: `python3 -c "from translator import translate; from config_loader import load_config; print(translate('hello', 'zh', load_config()))"`
Expected: 中文 translation

- [ ] **Step 3: Commit**

```bash
git add translator.py && git commit -m "feat: add LLM API translation"
```

---

## Task 4: Implement JSON Storage

**Files:**
- Modify: `json_storage.py`

- [ ] **Step 1: Implement save_translation**

```python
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
```

- [ ] **Step 2: Test JSON storage**

Run: `python3 -c "from json_storage import save_translation; print(save_translation('hello', '你好', '~/Desktop'))"`
Expected: Path to created JSON file

- [ ] **Step 3: Commit**

```bash
git add json_storage.py && git commit -m "feat: add JSON storage for translations"
```

---

## Task 5: Implement Main Alfred Script

**Files:**
- Modify: `translate.py`

- [ ] **Step 1: Implement full main function**

```python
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
```

- [ ] **Step 2: Commit**

```bash
git add translate.py && git commit -m "feat: implement main Alfred script"
```

---

## Task 6: Copy Alfred Workflow Library

**Files:**
- Create: `workflow/` directory with Alfred Workflow library

- [ ] **Step 1: Download/copy deanishe/alfred-workflow**

```bash
# Download from https://github.com/deanishe/alfred-workflow/archive/refs/tags/v3.0.0.tar.gz
curl -L https://github.com/deanishe/alfred-workflow/archive/refs/tags/v3.0.0.tar.gz -o /tmp/alfred-workflow.tar.gz
tar -xzf /tmp/alfred-workflow.tar.gz -C /tmp/
cp -r /tmp/alfred-workflow-3.0.0/workflow ./workflow
```

- [ ] **Step 2: Verify library structure**

Run: `ls workflow/`
Expected: `__init__.py`, `Workflow3.py` present

- [ ] **Step 3: Commit**

```bash
git add workflow/ && git commit -m "feat: add Alfred Workflow library"
```

---

## Task 7: Create README

**Files:**
- Create: `README.md`

- [ ] **Step 1: Write README**

```markdown
# Alfred LLM Translate Workflow

基于大模型的智能翻译 Alfred Workflow。

## 安装

1. 复制 `config.json.example` 为 `config.json`，填入 API 配置
2. 将 `workflow` 文件夹和 `translate.py` 放入 Alfred Workflow 目录
3. 在 Alfred 中创建新的 Workflow，添加 Script Filter
4. Script 设置为 `python3 translate.py "{query}"`

## 配置

`config.json`:

- `api_base`: API 地址
- `api_key`: API 密钥
- `model`: 模型名称
- `json_output_dir`: JSON 输出目录
```

- [ ] **Step 2: Commit**

```bash
git add README.md && git commit -m "docs: add README"
```

---

## Verification

Run: `python3 translate.py "hello"`
Expected: Alfred list with translated result

---

## Spec Coverage

| Spec Item | Task |
|-----------|------|
| 自动语言检测 | Task 2 |
| 调用 LLM 翻译 | Task 3 |
| 保存到 JSON | Task 4 |
| 结果交互选项 | Task 5 |
| config.json 配置 | Task 1 |

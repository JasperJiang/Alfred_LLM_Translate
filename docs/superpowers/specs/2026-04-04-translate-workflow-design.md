# Alfred LLM Translate Workflow 设计文档

## 概述

一个 Alfred Workflow Python 脚本，实现基于大模型的智能翻译功能。

## 功能需求

1. **翻译触发**：用户在 Alfred 输入框输入内容，按回车即触发翻译
2. **自动语言检测**：
   - 检测到中文 → 翻译成英语
   - 检测到英语 → 翻译成中文
   - 检测到其他语言 → 翻译成中文
3. **结果交互**：显示翻译结果，提供两个选项：
   - 保存到 JSON 文件
   - 复制到剪贴板
   - Esc 退出

## 技术方案

### 技术栈

- **Python 3**
- **Alfred Workflow 库**（deanishe/alfred-workflow）
- **OpenAI 兼容 API**（支持任何兼容 OpenAI 标准的大模型 API）
- **langdetect**：用于语言检测

### 目录结构

```
Alfred_LLMTranslate/
├── translate.py          # 主程序
├── config.json           # 配置文件
├── workflow/             # Alfred Workflow 库（从 deanishe/alfred-workflow 复制）
└── docs/
    └── superpowers/
        └── specs/
            └── 2026-04-04-translate-workflow-design.md
```

### config.json 配置项

```json
{
  "api_base": "https://api.example.com/v1",
  "api_key": "your-api-key",
  "model": "gpt-4o-mini",
  "json_output_dir": "~/Documents/Translations"
}
```

| 配置项 | 说明 |
|--------|------|
| api_base | 大模型 API 地址（OpenAI 兼容） |
| api_key | API 密钥 |
| model | 使用的模型名称 |
| json_output_dir | JSON 文件输出目录 |

### 翻译 Prompt

```
你是一个翻译专家。请将以下内容翻译成{target_lang}。

原文：{text}

只输出翻译结果，不要其他解释。
```

- 当输入为中文时，`target_lang` = "English"
- 当输入为英文时，`target_lang` = "中文"
- 当输入为其他语言时，`target_lang` = "中文"

### JSON 输出格式

输出文件命名：`{YYYY-MM-DD}.json`

每条记录格式：
```json
{
  "original": "hello",
  "translated": "你好",
  "timestamp": "2026-04-04T22:30:00"
}
```

### 工作流程步骤

1. 用户在 Alfred 输入框输入内容，按回车
2. Python 脚本接收输入内容
3. 使用 langdetect 检测语言
4. 根据检测结果确定目标语言
5. 调用大模型 API 进行翻译
6. 显示翻译结果 Alfred items：
   - Item 1: 翻译结果（arg=original|translated，保存用）
   - Item 2: 复制到剪贴板（arg=translated）
7. 用户选择后执行对应操作

### Alfred Workflow 配置

- **Input**：Script Filter（keyword 留空，直接输入触发）
- **Language**：Python 3
- **Script**：`python3 translate.py "{query}"`

## 错误处理

1. **API 调用失败**：显示错误信息到 Alfred
2. **语言检测失败**：默认翻译成中文
3. **JSON 写入失败**：提示用户检查目录权限
4. **网络超时**：设置 30 秒超时

## 后续优化点（可选）

- 添加翻译历史查询功能
- 支持自定义 Prompt
- 添加术语表功能

# Alfred LLM Translate 项目总结

## 项目概述

基于大模型的 Alfred Workflow 翻译工具，支持自动语言检测（中↔英互译）。

## 功能特性

- **自动语言检测**：输入中文→翻译成英文，输入英文→翻译成中文，其他语言→翻译成中文
- **OpenAI 兼容 API**：支持任何兼容 OpenAI 标准接口的大模型
- **翻译历史保存**：可保存到日期命名的 JSON 文件
- **环境变量配置**：通过 Alfred Workflow 环境变量配置 API，无需硬编码

## 项目结构

```
Alfred_LLMTranslate/
├── translate.py          # 主入口，直接输出 Alfred JSON 格式
├── translator.py         # 翻译逻辑、API 调用、语言检测
├── config_loader.py      # 配置加载（环境变量 + 本地 config.json）
├── json_storage.py       # JSON 文件存储
├── workflow/             # Alfred Workflow 库（已废弃，仅作参考）
├── pyproject.toml        # uv 项目配置
├── config.json.example   # 配置模板
└── README.md
```

## 配置方式

### Alfred Workflow 环境变量

在 Alfred Workflow 设置 → Environment 中配置：

| 变量名 | 说明 | 示例 |
|--------|------|------|
| `LLMT_API_BASE` | API 地址 | `https://api.openai.com/v1` |
| `LLMT_API_KEY` | API 密钥 | `sk-xxx` |
| `LLMT_MODEL` | 模型名称 | `gpt-4o-mini` |
| `LLMT_JSON_OUTPUT_DIR` | JSON 输出目录 | `~/Documents/Translations` |

## 使用方式

1. 在 Alfred 中创建 Workflow，添加 Script Filter
2. Keyword 设置为 `trans`（取消 with space 勾选）
3. Script: `python3 translate.py "{query}"`
4. 配置环境变量后，输入 `trans hello` 回车即可翻译

## 技术要点

### 直接输出 JSON 格式

不使用 `deanishe/alfred-workflow` 库，直接输出 Alfred 需要的 JSON 格式：

```python
def output_json(items):
    print(json.dumps({"items": items}, ensure_ascii=False, indent=2))
```

### 思考标签过滤

某些模型（如 DeepSeek）返回的 `<think>` 标签会被过滤：

```python
content = re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL).strip()
```

### 依赖

```toml
dependencies = [
    "langdetect>=1.0.9",
    "openai>=1.12.0",
]
```

## 开发历程

1. **初始化**：创建项目结构和 stub 文件
2. **语言检测**：集成 langdetect
3. **API 翻译**：实现 OpenAI 兼容 API 调用
4. **JSON 存储**：日期命名文件存储
5. **重写**：放弃 workflow 库，直接输出 JSON
6. **兼容性修复**：修复 Python 3 兼容问题
7. **配置优化**：改用 Alfred 环境变量
8. **OpenAI SDK**：替换 requests 为 openai 包，prompt 增加"不要思考"指令
9. **部署脚本**：添加 deploy.sh 用于复制文件到 Alfred workflow 目录，deploy.sh.example 作为模板，执行前会检查 ALFRED_PATH 是否已配置

## 注意事项

- Workflow 库已废弃，不影响主程序
- 必须配置 API 环境变量才能正常使用
- Keyword 建议设置并取消 "with space" 以避免实时搜索

## 保存功能

### save_to_file.py

Alfred Run Script Action 使用的保存脚本，处理两种情况：

- **第一个选项**（纯译文）：复制到剪贴板
- **第二个选项**（原文|译文格式）：保存到 JSON 文件

使用方式：
1. 在 Script Filter 后添加 Run Script Action
2. Script: `python3 save_to_file.py "{query}"`
3. 将两个选项都连接到 Run Script

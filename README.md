# Alfred LLM Translate Workflow

基于大模型的智能翻译 Alfred Workflow。

## 功能

- 自动检测语言方向（中文↔英文）
- 支持 OpenAI 兼容 API
- 翻译结果保存到 JSON 文件

## 安装

1. 在 Alfred 中创建新的 Workflow，添加 Script Filter
2. Script 设置为 `python3 translate.py "{query}"`
3. 在 Workflow 设置中配置环境变量

## 首次配置

首次使用时，如果未配置会提示：

```
⚠️ 需要配置 API
请在 Alfred Workflow 设置中配置 LLMT_API_KEY 等环境变量
```

在 Alfred Workflow 设置 → Environment Variables 中添加：

| 变量名 | 说明 | 示例 |
|--------|------|------|
| LLMT_API_BASE | API 地址 | `https://api.openai.com/v1` |
| LLMT_API_KEY | API 密钥 | `sk-xxx` |
| LLMT_MODEL | 模型名称 | `gpt-4o-mini` |
| LLMT_JSON_OUTPUT_DIR | JSON 输出目录 | `~/Documents/Translations` |

## 本地开发

```bash
# 安装依赖
uv sync

# 本地测试（需要 config.json）
python translate.py "hello"
```

## 项目结构

```
├── translate.py          # 主程序
├── translator.py          # 翻译逻辑
├── config_loader.py       # 配置加载
├── json_storage.py        # JSON 存储
├── workflow/              # Alfred Workflow 库
├── pyproject.toml          # uv 项目配置
└── README.md
```

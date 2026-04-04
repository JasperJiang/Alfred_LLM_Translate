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

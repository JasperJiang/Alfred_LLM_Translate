# Alfred LLM Translate Workflow

基于大模型的智能翻译 Alfred Workflow。

## 功能

- 自动检测语言方向（中文↔英文）
- 支持 OpenAI 兼容 API
- 翻译结果可复制到剪贴板或保存到 JSON 文件

## Alfred 集成步骤

### 1. 创建 Workflow

1. 打开 Alfred → **Workflows** → 点击左下角 **+**
2. 选择 **Blank Workflow**
3. 填写名称（如 `LLM Translate`）

### 2. 创建 Script Filter

1. 在右侧空白处右键 → **Inputs** → **Script Filter**
2. 配置：
   - **Keyword**: `trans`（取消勾选 "with space"）
   - **Language**: `/bin/bash`
   - **Script**: `python3 translate.py "{query}"`

### 3. 创建 Run Script Action

1. 在 Script Filter 后右键 → **Actions** → **Run Script**
2. 配置：
   - **Language**: `/bin/bash`
   - **Script**: `python3 save_to_file.py "{query}"`

### 4. 连接组件

1. 从 Script Filter 右下角拖动箭头到 Run Script
2. 两个组件应该连在一起

### 5. 配置环境变量

1. 右键 Workflow 名称 → **Workflow Settings**
2. 切换到 **Environment** 标签
3. 添加：

| 变量名 | 示例值 |
|--------|--------|
| `LLMT_API_BASE` | `https://api.openai.com/v1` |
| `LLMT_API_KEY` | `sk-xxx` |
| `LLMT_MODEL` | `gpt-4o-mini` |
| `LLMT_JSON_OUTPUT_DIR` | `~/Documents/Translations` |

### 6. 放置脚本文件

把以下文件放到同一个文件夹：

```
├── translate.py
├── save_to_file.py
├── translator.py
├── config_loader.py
├── json_storage.py
└── workflow/
```

### 7. 测试

1. 在 Alfred 输入 `trans hello`
2. 选择第一个选项：复制译文到剪贴板
3. 选择第二个选项：保存到 JSON 文件

## 配置说明

| 变量名 | 说明 | 必填 |
|--------|------|------|
| `LLMT_API_BASE` | API 地址 | 是 |
| `LLMT_API_KEY` | API 密钥 | 是 |
| `LLMT_MODEL` | 模型名称 | 是 |
| `LLMT_JSON_OUTPUT_DIR` | JSON 输出目录 | 否（默认 `~/Documents/Translations`） |

## 本地开发

```bash
# 安装依赖
uv sync
```

## 项目结构

```
├── translate.py          # 主程序（Script Filter 调用）
├── save_to_file.py       # 保存脚本（Run Script Action 调用）
├── translator.py          # 翻译逻辑
├── config_loader.py       # 配置加载
├── json_storage.py        # JSON 存储
├── workflow/              # Alfred Workflow 库（已废弃）
├── pyproject.toml          # uv 项目配置
└── README.md
```

# Alfred LLM Translate Workflow

基于大模型的智能翻译 Alfred Workflow。

## 功能

- 自动检测语言方向（中文↔英文）
- 支持 OpenAI 兼容 API（如 MiniMax、硅基流动等）
- 翻译结果可复制到剪贴板或保存到 JSON 文件
- 快速返回，无思考过程

## Alfred 集成步骤

### 1. 创建 Workflow

1. 打开 Alfred → **Workflows** → 点击左下角 **+**
2. 选择 **Blank Workflow**
3. 填写名称（如 `LLM Translate`）

### 2. 添加 Keyword Trigger

1. 在右侧空白处右键 → **Inputs** → **Keyword**
2. 配置：
   - **Keyword**: `trans`（取消勾选 "with space"）
   - ** фон (忽略)**:留空

### 3. 添加 Script Filter

1. 右键 **Keyword** → **Actions** → **Script Filter**
2. 配置：
   - **Language**: `/bin/bash`
   - **Script**:
     ```bash
     cd /path/to/project
     source .venv/bin/activate
     python3 translate.py "{query}"
     ```
   - 将 **Keyword** 的输出连接到 **Script Filter**

### 4. 添加 Run Script Action

1. 右键 **Script Filter** → **Actions** → **Run Script**
2. 配置：
   - **Language**: `/bin/bash`
   - **Script**:
     ```bash
     cd /path/to/project
     source .venv/bin/activate
     python3 save_to_file.py "{query}"
     ```
3. 将 **Script Filter** 的两个选项都连接到 **Run Script**

### 5. 配置环境变量

1. 右键 Workflow 名称 → **Workflow Settings**
2. 切换到 **Environment** 标签
3. 添加：

| 变量名 | 示例值 |
|--------|--------|
| `LLMT_API_BASE` | `https://api.minimaxi.com/v1` |
| `LLMT_API_KEY` | `sk-cp-xxx` |
| `LLMT_MODEL` | `MiniMax-M2.7` |
| `LLMT_JSON_OUTPUT_DIR` | `~/Documents/Translations` |

### 6. 部署脚本

使用 `deploy.sh` 一键部署到 Alfred workflow 目录：

```bash
# 1. 编辑 deploy.sh，设置 ALFRED_PATH 为你的 workflow 目录路径
# 2. 运行部署脚本
./deploy.sh
```

部署脚本会：
1. 检查 `ALFRED_PATH` 是否已配置
2. 验证目标目录是否存在
3. 复制所有必要文件
4. 询问是否在目标目录执行 `uv sync` 安装依赖

**提示**：`deploy.sh` 包含用户个人路径，已加入 `.gitignore`。如需提交到 git，可使用 `deploy.sh.example`（ALFRED_PATH 为空，执行时会报错提示配置）。

### 7. 安装依赖

在项目目录下运行：
```bash
uv sync
```

### 8. 测试

1. 在 Alfred 输入 `trans hello`
2. 选择第一个选项：复制译文到剪贴板
3. 选择第二个选项：保存到 JSON 文件

## 配置说明

### 方式一：Alfred 环境变量（用于 Workflow）

在 Workflow Settings → Environment 中配置：

| 变量名 | 说明 | 必填 |
|--------|------|------|
| `LLMT_API_BASE` | API 地址（OpenAI 兼容） | 是 |
| `LLMT_API_KEY` | API 密钥 | 是 |
| `LLMT_MODEL` | 模型名称 | 是 |
| `LLMT_JSON_OUTPUT_DIR` | JSON 输出目录 | 否 |

### 方式二：本地 config.json（用于本地开发测试）

复制示例配置并填入你的 API 信息：

```bash
cp config.json.example config.json
# 编辑 config.json，填入 api_key 等信息
```

| 变量名 | 说明 | 必填 |
|--------|------|------|
| `api_base` | API 地址（OpenAI 兼容） | 是 |
| `api_key` | API 密钥 | 是 |
| `model` | 模型名称 | 是 |
| `json_output_dir` | JSON 输出目录 | 否 |

## 本地开发

```bash
# 安装依赖
uv sync

# 测试翻译
python translate.py "hello"
```

## 项目结构

```
├── translate.py          # 主程序（Script Filter 调用）
├── save_to_file.py       # 保存脚本（Run Script Action 调用）
├── translator.py          # 翻译逻辑
├── config_loader.py       # 配置加载
├── json_storage.py        # JSON 存储
├── workflow/              # Alfred Workflow 库
├── deploy.sh              # 部署脚本（gitignored）
├── deploy.sh.example      # 部署脚本模板
├── pyproject.toml         # uv 项目配置
└── README.md
```

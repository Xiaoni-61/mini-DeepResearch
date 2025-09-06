# Mini DeepResearch

一个使用 LangGraph 构建的智能研究代理，支持自动化研究流程和结果保存。

## ✨ 功能特性

- 🔬 基于 LangGraph 的智能工作流
- 🤖 自动化研究代理
- 📋 智能生成研究计划
- 🔍 深度研究分析
- 📝 综合最终答案
- 💾 自动保存研究报告（Markdown格式）
- ⚡ 使用 uv 进行快速依赖管理

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd mini-DeepResearch
```

### 2. 安装 uv（如果尚未安装）

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. 配置环境变量

复制环境变量模板文件：
```bash
cp .env.example .env
```

编辑 `.env` 文件，配置你的 API 密钥：
```env
# 火山引擎 ARK API Key (必需)
ARK_API_KEY=your_ark_api_key_here

# 火山引擎 ARK Base URL
ARK_BASE_URL=https://ark.cn-beijing.volces.com/api/v3

# 火山引擎模型名称
ARK_MODEL=doubao-seed-1-6-flash-250715

# 可选：设置温度参数
TEMPERATURE=0.7
```

### 4. 安装依赖并运行

```bash
# 安装依赖
uv sync

# 运行项目
uv run python main.py
```

## 📖 使用说明

1. 运行项目后，选择预设问题或输入自定义问题
2. 系统将自动执行研究流程：
   - 📋 生成研究计划
   - 🔍 执行深度研究
   - 📝 综合最终答案
3. 研究结果将自动保存到 `save/` 文件夹中的 Markdown 文件

## 📁 项目结构

```
mini-DeepResearch/
├── .env.example          # 环境变量模板
├── .env                  # 环境变量配置（需要创建）
├── main.py              # 主程序入口
├── pyproject.toml       # 项目配置和依赖
├── save/                # 研究报告保存目录
├── src/
│   ├── research_agent.py # 研究代理核心逻辑
│   ├── prompts.py       # 提示词模板
│   └── tools/           # 工具模块
│       ├── __init__.py
│       ├── base_tool.py
│       └── text_analyzer.py
└── README.md
```

## 🔧 API 配置

本项目使用火山引擎的豆包模型。如需获取 API 密钥：

1. 访问 [火山引擎控制台](https://console.volcengine.com/)
2. 开通 ARK 服务
3. 创建 API 密钥
4. 将密钥配置到 `.env` 文件中

## 📝 研究报告

每次研究完成后，系统会自动生成包含以下内容的 Markdown 报告：

- 📋 基本信息（研究时间、执行步骤数）
- ❓ 研究问题
- 📋 研究计划
- 🔍 研究发现
- 📝 最终答案

文件命名格式：`时间戳_问题关键词.md`

## 🛠️ 开发说明

### 添加新工具

在 `src/tools/` 目录下创建新的工具类，继承 `BaseTool`：

```python
from .base_tool import BaseTool

class YourTool(BaseTool):
    def execute(self, **kwargs):
        # 实现你的工具逻辑
        pass
```

### 自定义提示词

编辑 `src/prompts.py` 文件中的提示词模板。

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！
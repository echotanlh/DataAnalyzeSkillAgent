# 配置说明

## 快速开始

1. 复制示例配置文件：
   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env` 文件，填入你的 DeepSeek API Key：
   ```
   DEEPSEEK_API_KEY=your_actual_api_key_here
   ```

3. 运行应用：
   ```bash
   python app.py
   ```

## 配置项说明

### DeepSeek API 配置

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `DEEPSEEK_API_KEY` | DeepSeek API 密钥（必填） | - |
| `DEEPSEEK_MODEL` | 使用的模型名称 | `deepseek-chat` |
| `DEEPSEEK_API_URL` | API 地址 | `https://api.deepseek.com/v1/chat/completions` |

### 应用配置

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `APP_HOST` | 服务器监听地址 | `0.0.0.0` |
| `APP_PORT` | 服务器端口 | `5000` |
| `APP_DEBUG` | 是否开启调试模式 | `True` |

### Agent 配置

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `MAX_ITERATIONS` | 最大迭代次数 | `5` |
| `TEMPERATURE` | AI 回复的随机性 (0-2) | `0.7` |

### 日志配置

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `LOG_LEVEL` | 日志级别 (DEBUG/INFO/WARNING/ERROR) | `INFO` |
| `LOG_FILE` | 日志文件名 | `agent_interaction.log` |

## 安全提示

⚠️ **重要：** `.env` 文件包含敏感的 API Key，请勿将其提交到版本控制系统。

项目已配置 `.gitignore` 自动忽略 `.env` 文件。

## 获取 API Key

访问 [DeepSeek 开放平台](https://platform.deepseek.com/) 注册并获取 API Key。

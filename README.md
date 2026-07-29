# vLLM Proxy

LLM网关，用于拦截和转发OpenCode发送给LLM的请求。

## 功能特性

- OpenAI兼容的API接口
- 支持多LLM Provider（OpenAI、DeepSeek、Anthropic等）
- 请求/响应日志记录
- 流式响应支持

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
export OPENAI_API_KEY=your-openai-api-key
export DEEPSEEK_API_KEY=your-deepseek-api-key
```

### 3. 配置模型

编辑 `config.yaml` 文件，添加需要代理的模型：

```yaml
models:
  gpt-4o:
    provider: openai
    api_key: ${OPENAI_API_KEY}
    base_url: https://api.openai.com/v1
    
  deepseek-chat:
    provider: deepseek
    api_key: ${DEEPSEEK_API_KEY}
    base_url: https://api.deepseek.com/v1
```

### 4. 启动服务

```bash
python -m app.main
```

或使用 uvicorn：

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## OpenCode 集成

在 OpenCode 配置文件中添加：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "vllm-proxy": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "vLLM Proxy",
      "options": {
        "baseURL": "http://localhost:8000/v1"
      },
      "models": {
        "gpt-4o": { "name": "GPT-4o (proxy)" },
        "deepseek-chat": { "name": "DeepSeek Chat" }
      }
    }
  }
}
```

## API 端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/v1/chat/completions` | POST | 聊天补全 |
| `/v1/completions` | POST | 文本补全 |
| `/v1/models` | GET | 列出已注册模型 |
| `/health` | GET | 健康检查 |

## 日志

请求日志保存在 `logs/` 目录下，格式为 JSON Lines：

```json
{
  "timestamp": "2026-07-17T10:30:00Z",
  "request_id": "abc-123",
  "model": "gpt-4o",
  "provider": "openai",
  "request": { ... },
  "response_status": 200,
  "latency_ms": 1250,
  "tokens": { "prompt": 150, "completion": 320, "total": 470 }
}
```
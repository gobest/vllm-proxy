# vLLM Proxy 详细设计方案

## 1. 概述

### 1.1 项目背景

vLLM Proxy 是一个 LLM 网关服务，用于拦截 OpenCode 发送给 LLM 的原始请求，并转发给已注册的 LLM 模型。通过提供 OpenAI 兼容的 API 接口，实现对多种 LLM Provider 的统一接入。

### 1.2 核心功能

| 功能 | 描述 |
|------|------|
| 请求拦截 | 作为中间层接收 OpenCode 发送的所有 LLM 请求 |
| 请求转发 | 将请求转发到配置的目标 LLM Provider |
| 日志记录 | 完整记录请求内容、响应结果、耗时、Token 使用量 |
| 流式响应 | 支持 SSE (Server-Sent Events) 流式传输 |
| 多 Provider 支持 | 支持 OpenAI、DeepSeek、Anthropic 等多种后端 |

### 1.3 技术栈

- **语言**: Python 3.10+
- **Web框架**: FastAPI
- **HTTP客户端**: httpx (支持异步和流式)
- **配置管理**: YAML + Pydantic
- **日志格式**: JSON Lines

---

## 2. 架构设计

### 2.1 整体架构

```
┌─────────────────────────────────────────────────────────────────────┐
│                           OpenCode Client                           │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ HTTP Request (OpenAI API format)
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         vLLM Proxy Gateway                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌───────────┐  │
│  │   Router    │──│   Proxy     │──│   Logger    │  │  Config   │  │
│  │  (FastAPI)  │  │  Service    │  │  Service    │  │  Loader   │  │
│  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │
│         │                │                │                │        │
│         └────────────────┴────────────────┴────────────────┘        │
│                                   │                                  │
│                          ┌────────┴────────┐                        │
│                          │  Model Registry │                        │
│                          │   (路由映射)     │                        │
│                          └─────────────────┘                        │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
                    ▼               ▼               ▼
            ┌───────────┐   ┌───────────┐   ┌───────────┐
            │  OpenAI   │   │ DeepSeek  │   │ Anthropic │
            │   API     │   │   API     │   │   API     │
            └───────────┘   └───────────┘   └───────────┘
```

### 2.2 请求处理流程

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│ Request │───▶│ Validate│───▶│ Lookup  │───▶│ Forward │───▶│  Log    │
│ Receive │    │ Request │    │  Model  │    │ Request │    │  Write  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘
                                                    │
                                                    ▼
                                            ┌─────────────┐
                                            │   Response  │
                                            │   (stream)  │
                                            └─────────────┘
```

### 2.3 模块职责

| 模块 | 文件 | 职责 |
|------|------|------|
| Config | `config.py` | 加载 YAML 配置，环境变量替换 |
| Model Registry | `models.py` | 管理已注册模型，提供模型查找 |
| Router | `routes/v1.py` | OpenAI 兼容 API 端点定义 |
| Proxy Service | `services/proxy.py` | HTTP 请求转发，流式响应处理 |
| Logger Service | `services/logger.py` | 请求/响应日志记录 |
| Schemas | `schemas/openai.py` | Pydantic 数据模型定义 |

---

## 3. 数据模型设计

### 3.1 配置模型

```python
# 配置层级结构
Config
├── ServerConfig (服务配置)
│   ├── host: str = "0.0.0.0"
│   └── port: int = 8000
├── models: dict[str, ModelConfig] (模型配置)
│   └── ModelConfig
│       ├── provider: str        # 提供商标识
│       ├── api_key: str         # API密钥
│       ├── base_url: str        # API端点
│       └── extra: dict          # 额外参数
└── LoggingConfig (日志配置)
    ├── enabled: bool = True
    ├── level: str = "INFO"
    ├── path: str = "./logs"
    └── format: str = "json"
```

### 3.2 OpenAI 兼容模型

```python
# 请求模型
ChatCompletionRequest
├── model: str                    # 模型名称
├── messages: list[ChatMessage]   # 对话消息列表
├── temperature: float?           # 温度参数
├── max_tokens: int?              # 最大生成token数
├── stream: bool?                 # 是否流式输出
└── ...                           # 其他参数

# 消息模型
ChatMessage
├── role: str                     # 角色: system/user/assistant
├── content: str | list           # 消息内容
└── name: str?                    # 可选名称

# 响应模型
ChatCompletionResponse
├── id: str                       # 响应ID
├── object: str = "chat.completion"
├── created: int                  # 创建时间戳
├── model: str                    # 模型名称
├── choices: list[Choice]         # 生成结果
└── usage: Usage?                 # Token使用量
```

### 3.3 日志模型

```json
{
  "timestamp": "2026-07-17T10:30:00.000Z",
  "request_id": "abc12345",
  "model": "gpt-4o",
  "provider": "openai",
  "request": {
    "messages": [...],
    "temperature": 0.7,
    "max_tokens": 4096,
    "stream": true
  },
  "response_status": 200,
  "response_body": {...},
  "latency_ms": 1250.45,
  "tokens": {
    "prompt": 150,
    "completion": 320,
    "total": 470
  }
}
```

---

## 4. API 设计

### 4.1 端点列表

| 端点 | 方法 | 描述 | 请求体 | 响应体 |
|------|------|------|--------|--------|
| `/v1/chat/completions` | POST | 聊天补全 | ChatCompletionRequest | ChatCompletionResponse / SSE Stream |
| `/v1/completions` | POST | 文本补全 | CompletionRequest | CompletionResponse |
| `/v1/models` | GET | 模型列表 | - | ModelListResponse |
| `/health` | GET | 健康检查 | - | `{status: "ok"}` |
| `/` | GET | 服务信息 | - | `{name, version, docs}` |

### 4.2 请求示例

**聊天补全请求**
```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, world!"}
    ],
    "temperature": 0.7,
    "stream": false
  }'
```

**流式聊天请求**
```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}],
    "stream": true
  }' \
  --no-buffer
```

**响应格式 (SSE)**
```
data: {"id":"chat-123","object":"chat.completion.chunk","choices":[{"delta":{"content":"Hello"},"finish_reason":null}]}

data: {"id":"chat-123","object":"chat.completion.chunk","choices":[{"delta":{"content":" there"},"finish_reason":null}]}

data: [DONE]
```

---

## 5. 核心流程设计

### 5.1 请求转发流程

```
┌──────────────────────────────────────────────────────────────────┐
│                        Request Forwarding                         │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. 接收请求                                                     │
│     └── FastAPI endpoint receives ChatCompletionRequest          │
│                                                                  │
│  2. 模型查找                                                     │
│     └── ModelRegistry.get_model(request.model)                   │
│                                                                  │
│  3. 构建目标请求                                                 │
│     ├── 添加 Authorization header                                │
│     ├── 处理 Provider 特定转换 (e.g. Anthropic)                  │
│     └── 设置请求 URL                                             │
│                                                                  │
│  4. 发送请求                                                     │
│     ├── 非流式: client.post() -> wait response                  │
│     └── 流式: client.stream() -> async iterate                  │
│                                                                  │
│  5. 记录日志                                                     │
│     └── RequestLogger.log_request()                              │
│                                                                  │
│  6. 返回响应                                                     │
│     ├── 非流式: JSONResponse                                     │
│     └── 流式: StreamingResponse (text/event-stream)             │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 5.2 Anthropic 兼容处理

由于 Anthropic API 与 OpenAI 格式不同，需要进行转换：

```python
# OpenAI 格式 -> Anthropic 格式转换
def convert_to_anthropic(openai_body: dict) -> dict:
    """
    OpenAI                        Anthropic
    ─────────────────────────────────────────
    system message (first)   ->   system parameter
    messages array           ->   messages array
    max_tokens               ->   max_tokens (required)
    temperature              ->   temperature
    """
    
    # 提取 system 消息
    system = None
    messages = []
    for msg in openai_body["messages"]:
        if msg["role"] == "system":
            system = msg["content"]
        else:
            messages.append(msg)
    
    return {
        "model": openai_body["model"],
        "messages": messages,
        "max_tokens": openai_body.get("max_tokens", 4096),
        "system": system,
        "temperature": openai_body.get("temperature"),
    }
```

### 5.3 流式响应处理

```python
async def forward_streaming_request(model, request_body):
    """
    SSE 流式响应处理
    
    1. 建立 HTTP 连接，设置 stream=True
    2. 异步迭代响应行
    3. 解析 SSE 格式 (data: {...})
    4. 转发给客户端
    5. 记录完整日志
    """
    async with client.stream("POST", url, json=body) as response:
        async for line in response.aiter_lines():
            if line.startswith("data: "):
                yield f"data: {line[6:]}\n\n"
            elif line == "data: [DONE]":
                yield "data: [DONE]\n\n"
                break
```

---

## 6. 配置设计

### 6.1 配置文件格式

```yaml
# config.yaml

server:
  host: 0.0.0.0      # 监听地址
  port: 8000         # 监听端口

models:
  # OpenAI 模型配置
  gpt-4o:
    provider: openai
    api_key: ${OPENAI_API_KEY}        # 环境变量引用
    base_url: https://api.openai.com/v1
    
  # DeepSeek 模型配置
  deepseek-chat:
    provider: deepseek
    api_key: ${DEEPSEEK_API_KEY}
    base_url: https://api.deepseek.com/v1
    
  # Anthropic 模型配置
  claude-3-sonnet:
    provider: anthropic
    api_key: ${ANTHROPIC_API_KEY}
    base_url: https://api.anthropic.com/v1

logging:
  enabled: true       # 是否启用日志
  level: INFO         # 日志级别
  path: ./logs        # 日志目录
  format: json        # 日志格式: json | text
```

### 6.2 环境变量支持

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `VLLM_PROXY_CONFIG` | 配置文件路径 | `config.yaml` |
| `OPENAI_API_KEY` | OpenAI API 密钥 | - |
| `DEEPSEEK_API_KEY` | DeepSeek API 密钥 | - |
| `ANTHROPIC_API_KEY` | Anthropic API 密钥 | - |

配置中使用 `${VAR_NAME}` 语法引用环境变量。

---

## 7. 日志设计

### 7.1 日志存储

- **位置**: `{logging.path}/requests-{YYYY-MM-DD}.jsonl`
- **格式**: JSON Lines (每行一个 JSON 对象)
- **编码**: UTF-8

### 7.2 日志字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| `timestamp` | string | ISO 8601 时间戳 |
| `request_id` | string | 请求唯一标识 (8位UUID) |
| `model` | string | 请求的模型名称 |
| `provider` | string | 提供商标识 |
| `request` | object | 原始请求内容 |
| `response_status` | int | HTTP 响应状态码 |
| `response_body` | object | 响应内容 (非流式) |
| `latency_ms` | float | 请求耗时 (毫秒) |
| `tokens` | object | Token 使用统计 |
| `error` | string | 错误信息 (如果有) |

### 7.3 日志示例

```json
{"timestamp":"2026-07-17T10:30:00.123Z","request_id":"a1b2c3d4","model":"gpt-4o","provider":"openai","request":{"messages":[{"role":"user","content":"Hello"}],"temperature":0.7,"stream":false},"response_status":200,"latency_ms":1250.45,"tokens":{"prompt":10,"completion":5,"total":15}}
```

---

## 8. OpenCode 集成

### 8.1 OpenCode 配置

在 `~/.config/opencode/opencode.json` 或项目根目录的 `opencode.json` 中配置：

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
        "gpt-4o": {
          "name": "GPT-4o (via proxy)",
          "limit": {
            "context": 128000,
            "output": 16384
          }
        },
        "deepseek-chat": {
          "name": "DeepSeek Chat",
          "limit": {
            "context": 64000,
            "output": 8192
          }
        }
      }
    }
  },
  "model": "vllm-proxy/gpt-4o"
}
```

### 8.2 请求流向

```
OpenCode                    vLLM Proxy                    Provider
   │                            │                            │
   │ POST /v1/chat/completions  │                            │
   │───────────────────────────▶│                            │
   │                            │ Lookup model config         │
   │                            │─────────┐                  │
   │                            │         │                  │
   │                            │◀────────┘                  │
   │                            │                            │
   │                            │ Forward request             │
   │                            │───────────────────────────▶│
   │                            │                            │
   │                            │ Log request                │
   │                            │─────────┐                  │
   │                            │         │                  │
   │                            │◀────────┘                  │
   │                            │                            │
   │                            │ Response (stream)          │
   │                            │◀───────────────────────────│
   │                            │                            │
   │ Response (SSE stream)      │                            │
   │◀───────────────────────────│                            │
   │                            │                            │
   │                            │ Log response               │
   │                            │─────────┐                  │
   │                            │◀────────┘                  │
```

---

## 9. 部署设计

### 9.1 本地开发

```bash
# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export OPENAI_API_KEY=sk-xxx

# 启动服务 (开发模式)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 9.2 生产部署

```bash
# 使用 gunicorn + uvicorn
pip install gunicorn

gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### 9.3 Docker 部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/
COPY config.yaml .

ENV VLLM_PROXY_CONFIG=/app/config.yaml

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t vllm-proxy .
docker run -d \
  -p 8000:8000 \
  -e OPENAI_API_KEY=sk-xxx \
  -v $(pwd)/config.yaml:/app/config.yaml \
  vllm-proxy
```

---

## 10. 扩展设计

### 10.1 未来可扩展功能

| 功能 | 描述 | 优先级 |
|------|------|--------|
| 请求修改 Hook | 在转发前修改请求内容 | 高 |
| 响应修改 Hook | 在返回前修改响应内容 | 高 |
| 请求限流 | 基于 IP/用户 的请求限流 | 中 |
| 负载均衡 | 多实例负载均衡 | 中 |
| 缓存 | 响应缓存，减少重复请求 | 中 |
| Prometheus 指标 | 监控指标导出 | 低 |
| Web Dashboard | 日志查看 Web 界面 | 低 |

### 10.2 插件化设计 (预留)

```python
# 插件接口设计
class ProxyPlugin:
    def before_request(self, request: dict) -> dict:
        """请求前钩子"""
        return request
    
    def after_response(self, response: dict) -> dict:
        """响应后钩子"""
        return response
    
    def on_stream_chunk(self, chunk: str) -> str:
        """流式数据块钩子"""
        return chunk

# 在 config.yaml 中配置
plugins:
  - name: request-modifier
    enabled: true
    config:
      add_system_prompt: "You are a helpful assistant."
```

---

## 11. 错误处理

### 11.1 错误响应格式

```json
{
  "error": {
    "message": "Model 'unknown-model' not found",
    "type": "NotFoundError",
    "code": "model_not_found"
  }
}
```

### 11.2 错误类型

| HTTP 状态码 | 错误类型 | 说明 |
|-------------|----------|------|
| 400 | BadRequestError | 请求参数错误 |
| 404 | NotFoundError | 模型不存在 |
| 401 | AuthenticationError | API 密钥无效 |
| 429 | RateLimitError | 请求频率超限 |
| 500 | InternalError | 内部服务错误 |
| 502 | BadGatewayError | 上游服务错误 |

---

## 12. 性能考量

### 12.1 连接池管理

```python
# httpx AsyncClient 连接池配置
client = httpx.AsyncClient(
    timeout=300.0,
    limits=httpx.Limits(
        max_keepalive_connections=20,
        max_connections=100,
        keepalive_expiry=30.0,
    )
)
```

### 12.2 内存优化

- 流式响应直接透传，不缓存完整响应体
- 日志使用追加写入，避免大内存占用
- 使用异步 I/O，避免阻塞

### 12.3 并发处理

- FastAPI 原生支持异步，可处理大量并发连接
- 每个 worker 独立进程，避免 GIL 影响
- 推荐生产环境 4-8 workers

---

## 附录 A: 文件清单

```
vllm-proxy/
├── app/
│   ├── __init__.py          # 包初始化
│   ├── main.py              # FastAPI 应用入口
│   ├── config.py            # 配置加载模块
│   ├── models.py            # 模型注册管理
│   ├── routes/
│   │   ├── __init__.py
│   │   └── v1.py            # OpenAI 兼容 API 路由
│   ├── services/
│   │   ├── __init__.py
│   │   ├── proxy.py         # 请求代理服务
│   │   └── logger.py        # 日志记录服务
│   └── schemas/
│       ├── __init__.py
│       └── openai.py        # Pydantic 数据模型
├── logs/                     # 日志目录
├── config.yaml              # 模型配置文件
├── requirements.txt         # Python 依赖
├── README.md                # 项目说明
├── DESIGN.md                # 设计文档 (本文件)
└── .gitignore               # Git 忽略配置
```

## 附录 B: API 参考

详见 FastAPI 自动生成的文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json
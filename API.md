# API Documentation

The Granite-4.0 WebUI provides a RESTful API for programmatic access.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, no authentication is required. For production use, implement authentication middleware.

## Endpoints

### 1. Health Check

Check if the server is running and model is loaded.

**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2025-01-15T10:30:00.000000"
}
```

**Example:**
```bash
curl http://localhost:8000/api/health
```

---

### 2. Get Model Information

Retrieve detailed information about the loaded model.

**Endpoint:** `GET /api/model/info`

**Response:**
```json
{
  "info": {
    "model_name": "ibm-granite/granite-4.0-h-1b",
    "device": "cuda",
    "dtype": "torch.bfloat16",
    "parameters": 1500000000,
    "vocab_size": 49152,
    "max_context": 128000
  },
  "timestamp": "2025-01-15T10:30:00.000000"
}
```

**Example:**
```bash
curl http://localhost:8000/api/model/info
```

---

### 3. Chat (Non-Streaming)

Send a chat message and receive a complete response.

**Endpoint:** `POST /api/chat`

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "What is machine learning?"
    }
  ],
  "max_tokens": 1024,
  "temperature": 0.7,
  "top_p": 0.9,
  "top_k": 50,
  "repetition_penalty": 1.0
}
```

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| messages | array | Yes | - | Array of message objects with `role` and `content` |
| max_tokens | integer | No | 1024 | Maximum tokens to generate (1-4096) |
| temperature | float | No | 0.7 | Sampling temperature (0.0-2.0) |
| top_p | float | No | 0.9 | Nucleus sampling (0.0-1.0) |
| top_k | integer | No | 50 | Top-k sampling (1-100) |
| repetition_penalty | float | No | 1.0 | Repetition penalty (1.0-2.0) |

**Response:**
```json
{
  "message": "Machine learning is a subset of artificial intelligence...",
  "timestamp": "2025-01-15T10:30:00.000000",
  "model_info": {
    "model_name": "ibm-granite/granite-4.0-h-1b",
    "device": "cuda",
    "dtype": "torch.bfloat16",
    "parameters": 1500000000,
    "vocab_size": 49152,
    "max_context": 128000
  }
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "What is machine learning?"}
    ],
    "temperature": 0.7,
    "max_tokens": 1024
  }'
```

**Python Example:**
```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    json={
        "messages": [
            {"role": "user", "content": "What is machine learning?"}
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }
)

data = response.json()
print(data["message"])
```

---

### 4. Chat (Streaming)

Send a chat message and receive a streaming response.

**Endpoint:** `POST /api/chat/stream`

**Request Body:** Same as `/api/chat`

**Response:** Server-Sent Events (SSE) stream

**Event Format:**
```
data: {"chunk": "Hello", "done": false}

data: {"chunk": " world", "done": false}

data: {"chunk": "", "done": true}
```

**Example:**
```bash
curl -X POST http://localhost:8000/api/chat/stream \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Hello!"}
    ]
  }' \
  --no-buffer
```

**Python Example:**
```python
import requests
import json

response = requests.post(
    "http://localhost:8000/api/chat/stream",
    json={
        "messages": [
            {"role": "user", "content": "Tell me a story"}
        ],
        "temperature": 0.8,
        "max_tokens": 2048
    },
    stream=True
)

for line in response.iter_lines():
    if line:
        line = line.decode('utf-8')
        if line.startswith('data: '):
            data = json.loads(line[6:])
            if data.get('chunk'):
                print(data['chunk'], end='', flush=True)
            if data.get('done'):
                print("\n[Done]")
                break
```

**JavaScript Example:**
```javascript
const eventSource = new EventSource('/api/chat/stream');

eventSource.onmessage = (event) => {
    const data = JSON.parse(event.data);

    if (data.chunk) {
        console.log(data.chunk);
    }

    if (data.done) {
        eventSource.close();
    }
};

eventSource.onerror = (error) => {
    console.error('Stream error:', error);
    eventSource.close();
};
```

---

### 5. Reload Model

Unload and reload the model (useful for clearing memory or switching models).

**Endpoint:** `POST /api/model/reload`

**Response:**
```json
{
  "status": "success",
  "message": "Model reloaded successfully",
  "timestamp": "2025-01-15T10:30:00.000000"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/api/model/reload
```

---

## Error Responses

All endpoints return standard HTTP status codes:

**400 Bad Request**
```json
{
  "detail": "Invalid request parameters"
}
```

**500 Internal Server Error**
```json
{
  "detail": "Model inference failed: [error details]"
}
```

**503 Service Unavailable**
```json
{
  "detail": "Model not loaded"
}
```

---

## Message Format

Messages follow the chat format:

```json
{
  "role": "user|assistant|system",
  "content": "Message text"
}
```

**Roles:**
- `user` - User messages
- `assistant` - Model responses
- `system` - System prompts (optional)

**Example Conversation:**
```json
{
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful coding assistant."
    },
    {
      "role": "user",
      "content": "Write a Python function to sort a list"
    },
    {
      "role": "assistant",
      "content": "Here's a function to sort a list: ..."
    },
    {
      "role": "user",
      "content": "Can you add error handling?"
    }
  ]
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. For production:
- Implement rate limiting middleware
- Add authentication
- Monitor resource usage
- Set max concurrent requests

---

## WebSocket Support (Future)

WebSocket support for real-time bidirectional communication is planned for a future release.

---

## Interactive API Documentation

FastAPI provides interactive API documentation:

**Swagger UI:** `http://localhost:8000/docs`
**ReDoc:** `http://localhost:8000/redoc`

These interfaces allow you to:
- Explore all endpoints
- Test API calls directly
- View request/response schemas
- Download OpenAPI specification

---

## SDK Examples

### Python SDK Example

```python
import requests
from typing import List, Dict

class GraniteClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs
    ) -> str:
        response = requests.post(
            f"{self.base_url}/api/chat",
            json={
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                **kwargs
            }
        )
        response.raise_for_status()
        return response.json()["message"]

    def chat_stream(
        self,
        messages: List[Dict[str, str]],
        **kwargs
    ):
        response = requests.post(
            f"{self.base_url}/api/chat/stream",
            json={"messages": messages, **kwargs},
            stream=True
        )
        response.raise_for_status()

        for line in response.iter_lines():
            if line:
                line = line.decode('utf-8')
                if line.startswith('data: '):
                    import json
                    data = json.loads(line[6:])
                    if data.get('chunk'):
                        yield data['chunk']
                    if data.get('done'):
                        break

# Usage
client = GraniteClient()

# Simple chat
response = client.chat([
    {"role": "user", "content": "Hello!"}
])
print(response)

# Streaming chat
for chunk in client.chat_stream([
    {"role": "user", "content": "Tell me a story"}
]):
    print(chunk, end='', flush=True)
```

### Node.js Example

```javascript
const axios = require('axios');

class GraniteClient {
    constructor(baseURL = 'http://localhost:8000') {
        this.baseURL = baseURL;
    }

    async chat(messages, options = {}) {
        const response = await axios.post(
            `${this.baseURL}/api/chat`,
            {
                messages,
                temperature: 0.7,
                max_tokens: 1024,
                ...options
            }
        );
        return response.data.message;
    }

    async getModelInfo() {
        const response = await axios.get(
            `${this.baseURL}/api/model/info`
        );
        return response.data.info;
    }
}

// Usage
const client = new GraniteClient();

(async () => {
    const response = await client.chat([
        { role: 'user', content: 'What is AI?' }
    ]);
    console.log(response);

    const info = await client.getModelInfo();
    console.log(info);
})();
```

---

## Performance Considerations

1. **Batch Requests**: For multiple independent queries, send them sequentially rather than overwhelming the server
2. **Context Management**: Keep message history reasonable (< 10-20 messages for best performance)
3. **Streaming**: Use streaming for better perceived performance in user-facing applications
4. **Token Limits**: Be mindful of `max_tokens` - larger values = slower responses
5. **Concurrent Requests**: Limit concurrent requests based on available GPU memory

---

## Security Notes

For production deployment:

1. **Add Authentication**: Implement API key or OAuth
2. **Rate Limiting**: Prevent abuse
3. **Input Validation**: Sanitize all inputs
4. **HTTPS**: Use SSL/TLS encryption
5. **CORS**: Configure appropriate CORS policies
6. **Logging**: Monitor and log all requests
7. **Content Filtering**: Implement safety filters if needed

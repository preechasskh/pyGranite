# Usage Guide for Granite-4.0 WebUI

## Quick Start

1. Start the server:
   ```bash
   python backend/app.py
   ```
   Or use the launcher scripts:
   - Windows: `run.bat`
   - Linux/Mac: `./run.sh`

2. Open browser to `http://localhost:8000`

3. Start chatting!

## Interface Overview

### Chat Area (Center)
- **Main conversation area** - View messages from you and the model
- **Message input** - Type your messages here
  - Press `Enter` to send
  - Press `Shift+Enter` for new line
- **Send button** - Click to send message (or use Enter)

### Settings Sidebar (Left)

#### Generation Parameters

**Temperature (0.0 - 2.0)**
- Controls randomness in responses
- `0.0` - Deterministic, always picks most likely token
- `0.7` - Balanced (recommended for most uses)
- `1.5-2.0` - Very creative, more random
- **Use cases:**
  - Code generation: 0.1-0.3
  - General chat: 0.7-0.9
  - Creative writing: 1.2-1.8

**Top P (0.0 - 1.0)**
- Nucleus sampling threshold
- `0.9` - Consider top 90% probability mass (recommended)
- Lower values = more focused responses
- Higher values = more diverse responses
- **Tip:** Use with temperature for fine control

**Top K (1 - 100)**
- Number of top tokens to consider
- `50` - Standard setting (recommended)
- Lower = more focused, deterministic
- Higher = more diverse possibilities
- **Tip:** Combine with top-p for best results

**Max Tokens (64 - 4096)**
- Maximum length of response
- `1024` - Good balance (recommended)
- Longer = more detailed but slower
- Shorter = faster but may cut off
- **Note:** Affects generation time and GPU memory

**Repetition Penalty (1.0 - 2.0)**
- Prevents repetitive text
- `1.0` - No penalty
- `1.2` - Moderate penalty (recommended)
- `1.5+` - Strong penalty
- **Use if:** Model repeats phrases too much

**Enable Streaming**
- ✅ Checked - See tokens as they generate (responsive)
- ❌ Unchecked - Wait for complete response (faster total time)
- **Recommended:** Keep enabled for better UX

#### Actions

**Clear Chat**
- Removes all messages from conversation
- Starts fresh conversation
- **Warning:** Cannot be undone

**Reload Model**
- Unloads and reloads the model
- Useful if model becomes unstable
- Takes 1-2 minutes
- **Note:** Clears GPU memory

### Model Info (Bottom Left)
- **Model name** - Currently loaded model
- **Device** - CUDA (GPU) or CPU
- **Parameters** - Model size (1.5B)

## Use Cases & Tips

### 1. Code Generation

**Recommended Settings:**
```
Temperature: 0.2
Top P: 0.9
Top K: 40
Max Tokens: 2048
```

**Example Prompts:**
```
Write a Python function to calculate fibonacci numbers

Create a React component for a user profile card

Explain this code: [paste code]
```

### 2. Question Answering

**Recommended Settings:**
```
Temperature: 0.5
Top P: 0.9
Top K: 50
Max Tokens: 1024
```

**Example Prompts:**
```
What is machine learning?

Explain the difference between REST and GraphQL

How does photosynthesis work?
```

### 3. Summarization

**Recommended Settings:**
```
Temperature: 0.3
Top P: 0.9
Top K: 40
Max Tokens: 512
```

**Example Prompts:**
```
Summarize this article: [paste text]

Give me the key points from: [paste document]

TL;DR: [paste long text]
```

### 4. Creative Writing

**Recommended Settings:**
```
Temperature: 1.2
Top P: 0.95
Top K: 60
Max Tokens: 2048
```

**Example Prompts:**
```
Write a short story about a robot learning to paint

Continue this story: [paste beginning]

Create a poem about the ocean
```

### 5. Text Classification

**Recommended Settings:**
```
Temperature: 0.1
Top P: 0.9
Top K: 30
Max Tokens: 256
```

**Example Prompts:**
```
Classify this review as positive, negative, or neutral: [review]

What category does this belong to: [text]

Is this spam? [message]
```

### 6. Multilingual Chat

**Supported Languages:**
- English, French, German, Spanish
- Portuguese, Japanese, Korean, Arabic
- Chinese, Hindi, Italian, Dutch

**Tip:** The model works best in English but can handle other languages

## Advanced Features

### System Prompts

Add a system message at the start of conversation:

```
You are a helpful coding assistant specialized in Python.
```

Then ask coding questions for more focused responses.

### Context Management

The model supports up to 128K tokens, but for best performance:
- Keep conversations focused
- Start new chat for new topics
- Use Clear Chat to reset context

### Function Calling (Advanced)

The model supports tool/function calling. Format:

```json
{
  "name": "get_weather",
  "description": "Get current weather",
  "parameters": {
    "location": "string"
  }
}
```

Then ask: "What's the weather in Paris?"

## Performance Optimization

### For Faster Responses:
1. Reduce `max_tokens` to 512 or less
2. Lower `temperature` to 0.3-0.5
3. Disable streaming (counter-intuitive but true)
4. Use GPU if available

### For Better Quality:
1. Increase `max_tokens` to 2048+
2. Adjust `temperature` based on task
3. Use `repetition_penalty` if needed
4. Provide clear, specific prompts

### For Lower Memory Usage:
1. Keep `max_tokens` under 1024
2. Clear chat frequently
3. Reload model if memory grows
4. Close other GPU applications

## Troubleshooting

### Responses are repetitive
- Increase `repetition_penalty` to 1.2-1.5
- Lower `temperature` slightly
- Adjust `top_k` to 30-40

### Responses are too random/nonsensical
- Lower `temperature` to 0.5-0.7
- Lower `top_p` to 0.8-0.9
- Reduce `top_k` to 30-40

### Responses cut off mid-sentence
- Increase `max_tokens`
- Model may have hit token limit
- Try rephrasing for shorter responses

### Slow generation
- Check if using CPU (should use GPU)
- Reduce `max_tokens`
- Close other applications
- Check GPU memory usage

### Model doesn't understand prompt
- Be more specific and clear
- Provide examples in prompt
- Break complex requests into steps
- Check for typos or unclear phrasing

## Best Practices

1. **Start Simple** - Begin with default settings
2. **Iterate** - Adjust one parameter at a time
3. **Be Specific** - Clear prompts = better responses
4. **Provide Context** - Give relevant background info
5. **Use Examples** - Show what you want in prompt
6. **Monitor Resources** - Watch GPU memory usage
7. **Save Good Settings** - Note what works for different tasks
8. **Experiment** - Try different parameter combinations

## Keyboard Shortcuts

- `Enter` - Send message
- `Shift+Enter` - New line in message
- `Ctrl+R` - Reload page (refresh UI)

## API Usage (Advanced)

You can also use the API directly:

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "Hello!"}],
    "temperature": 0.7,
    "max_tokens": 1024
  }'
```

See API documentation at: `http://localhost:8000/docs`

## Getting Help

If something doesn't work:
1. Check the terminal/console for error messages
2. Verify model is loaded (check status indicator)
3. Try reloading the model
4. Restart the server
5. Check SETUP.md for troubleshooting
6. Review logs for specific errors

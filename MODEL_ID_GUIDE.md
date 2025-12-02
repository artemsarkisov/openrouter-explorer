# Model ID Quick Reference Guide

## Model ID Format

All model IDs in OpenRouter follow this format:
```
provider/model-name
```

## Popular Models

### OpenAI Models
```
openai/gpt-4o
openai/gpt-4o-mini
openai/gpt-4-turbo
openai/gpt-4
openai/gpt-3.5-turbo
```

### Anthropic Models (Claude)
```
anthropic/claude-3.5-sonnet
anthropic/claude-3.5-haiku
anthropic/claude-3-opus
anthropic/claude-3-sonnet
```

### Google Models
```
google/gemini-2.0-flash-exp
google/gemini-pro-1.5
google/gemini-flash-1.5
```

### Meta Models (Llama)
```
meta-llama/llama-3.3-70b-instruct
meta-llama/llama-3.1-405b-instruct
meta-llama/llama-3.1-70b-instruct
```

### DeepSeek Models
```
deepseek/deepseek-chat
deepseek/deepseek-reasoner
```

### Other Popular Models
```
x-ai/grok-2-vision-1212          # xAI's Grok
mistralai/mistral-large           # Mistral AI
perplexity/llama-3.1-sonar-large # Perplexity
cohere/command-r-plus             # Cohere
```

## How to Use Model IDs

### In the Interactive CLI

1. **Run the explorer:**
   ```bash
   uv run python openrouter_explorer.py
   ```

2. **View available models:**
   - Select option `1` to see first 10 models
   - Select option `2` to see all available models
   - Select option `4` to see popular model IDs

3. **Use a specific model:**
   - Select option `6` for basic chat with custom model
   - When prompted, enter the full model ID:
     ```
     Enter model ID: anthropic/claude-3.5-sonnet
     ```

### Example Usage

```
================================================================================
OPENROUTER API EXPLORER
================================================================================
1. List Models (first 10)
2. List All Models
3. List Providers
4. Show Popular Model IDs  ← Start here to see examples!
5. Test Basic Chat (GPT-3.5-turbo)
6. Test Basic Chat (Custom Model)  ← Use this to test any model
7. Test Streaming Chat
8. Test Tool Calling
9. Get Model Info
0. Exit
================================================================================

Enter your choice (0-9): 6

--------------------------------------------------------------------------------
Model ID Format: provider/model-name
Examples: openai/gpt-4, anthropic/claude-3.5-sonnet
(Use option 4 to see more examples)
--------------------------------------------------------------------------------

Enter model ID: anthropic/claude-3.5-sonnet
Enter prompt: Explain quantum computing in simple terms
```

### In Python Code

```python
from openrouter_explorer import OpenRouterExplorer

explorer = OpenRouterExplorer()

# Test with GPT-4
explorer.test_basic_chat(
    model="openai/gpt-4",
    prompt="Explain quantum computing"
)

# Test with Claude
explorer.test_basic_chat(
    model="anthropic/claude-3.5-sonnet",
    prompt="Write a haiku about AI"
)

# Test streaming with Gemini
explorer.test_streaming_chat(
    model="google/gemini-2.0-flash-exp",
    prompt="Tell me a short story"
)
```

## Finding More Models

### Option 1: Use the CLI
Run the explorer and select option `2` to list all available models with their exact IDs.

### Option 2: List Models Programmatically
```python
explorer = OpenRouterExplorer()
models = explorer.list_models()
```

### Option 3: Check OpenRouter Documentation
Visit: https://openrouter.ai/models

## Common Mistakes

❌ **Wrong:** `gpt-4` (missing provider)
✅ **Correct:** `openai/gpt-4`

❌ **Wrong:** `claude-3.5-sonnet` (missing provider)
✅ **Correct:** `anthropic/claude-3.5-sonnet`

❌ **Wrong:** `OpenAI/GPT-4` (wrong capitalization)
✅ **Correct:** `openai/gpt-4`

## Model Capabilities

Not all models support all features:

| Feature | Supported Models |
|---------|-----------------|
| Basic Chat | All models |
| Streaming | Most models |
| Tool/Function Calling | GPT-4, GPT-4o, Claude 3+, Gemini Pro |
| Vision | GPT-4-vision, Claude 3+, Gemini Pro, Grok-vision |

To check if a model supports specific features, use option `9` (Get Model Info) in the interactive CLI.

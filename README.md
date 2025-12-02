# OpenRouter API Explorer

A minimal Python CLI project for exploring OpenRouter's API capabilities, including model/provider listing, chat completions, streaming, and tool calling.

## Features

- **Model & Provider Discovery**: List all 300+ available models and 69+ providers
- **Basic Chat Completion**: Test chat completions with any model
- **SSE Streaming**: Real-time streaming responses
- **Multi-Model Switching**: Dynamically switch between different providers and models
- **Tool/Function Calling**: Test function calling capabilities
- **Interactive CLI**: Menu-driven interface for exploration
- **Non-Interactive Demo**: Automated demonstration script

## Quick Start

### 1. Install Dependencies

```bash
uv sync
```

### 2. Run the Demo

```bash
uv run python demo.py
```

This will automatically demonstrate all features:
- List first 10 models
- List all providers
- Test basic chat with GPT-3.5-turbo
- Test streaming chat
- Test with Claude 3.5 Haiku
- Test tool/function calling

### 3. Interactive Exploration

```bash
uv run python openrouter_explorer.py
```

The interactive menu will guide you:

```
================================================================================
OPENROUTER API EXPLORER
================================================================================
1. List Models (first 10)
2. List All Models
3. List Providers
4. Show Popular Model IDs  ← See example model IDs here!
5. Test Basic Chat (GPT-3.5-turbo)
6. Test Basic Chat (Custom Model)
7. Test Streaming Chat
8. Test Tool Calling
9. Get Model Info
0. Exit
================================================================================
```

**💡 First time using?** Select option `4` to see popular model IDs and learn the format!

## How to Use Model IDs

Model IDs follow the format: `provider/model-name`

### Quick Examples
```
openai/gpt-4
anthropic/claude-3.5-sonnet
google/gemini-2.0-flash-exp
meta-llama/llama-3.3-70b-instruct
```

### In the Interactive CLI

1. Select option `4` to view popular model IDs
2. Select option `6` to test any model
3. When prompted, enter the full model ID:
   ```
   Enter model ID: anthropic/claude-3.5-sonnet
   ```

### Finding Available Models

- **Option 1:** Select menu option `1` or `2` to list all models
- **Option 2:** Check `MODEL_ID_GUIDE.md` for popular models
- **Option 3:** Visit https://openrouter.ai/models

For detailed examples and usage, see **[MODEL_ID_GUIDE.md](MODEL_ID_GUIDE.md)**

## Project Structure

```
.
├── .env                      # API key configuration
├── openrouter_explorer.py    # Main explorer class and interactive CLI
├── demo.py                   # Non-interactive demonstration script
├── MODEL_ID_GUIDE.md         # Complete guide to model IDs and usage
├── pyproject.toml            # Project dependencies
├── README.md                 # This file
└── CLAUDE.md                 # AI assistant guidance
```

## Configuration

The API key is stored in `.env`:

```
OPENROUTER_API_KEY=sk-or-v1-...
```

## Tested Features

 **Model Listing** - Successfully retrieves all available models
 **Provider Listing** - Lists all 69+ providers with details
 **Basic Chat** - Works with GPT-3.5, GPT-4, Claude, and others
 **SSE Streaming** - Real-time token-by-token streaming
 **Multi-Model Switching** - Dynamic model selection
 **Tool Calling** - Function calling with compatible models (GPT-4, etc.)

## Example Usage

### List Models
```python
from openrouter_explorer import OpenRouterExplorer

explorer = OpenRouterExplorer()
models = explorer.list_models(limit=10)
```

### Basic Chat
```python
explorer.test_basic_chat(
    model="openai/gpt-4",
    prompt="Explain quantum computing"
)
```

### Streaming Chat
```python
explorer.test_streaming_chat(
    model="anthropic/claude-3.5-haiku",
    prompt="Write a story"
)
```

### Tool Calling
```python
explorer.test_tool_calling(model="openai/gpt-4o-mini")
```

## Requirements

- Python 3.13+
- `uv` package manager
- OpenRouter API key

## Notes

- The project demonstrates core OpenRouter capabilities
- All features are tested and working
- The API key is configured in `.env` and excluded from git
- Interactive mode allows flexible testing of any model/prompt combination

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

OpenRouter API exploration project using Python and the OpenRouter SDK. This project provides CLI tools to explore OpenRouter's API capabilities including model/provider listing, chat completions, streaming, and tool calling.

## Development Commands

This project uses `uv` for Python package management:

- **Install dependencies**: `uv sync`
- **Run the automated demo**: `uv run python demo.py`
- **Run interactive explorer**: `uv run python openrouter_explorer.py`
- **Add a new dependency**: `uv add <package-name>`

## Project Structure

- `openrouter_explorer.py` - Main OpenRouterExplorer class with interactive CLI menu
- `demo.py` - Non-interactive demonstration script that runs all tests
- `.env` - API key configuration (not in git)
- `pyproject.toml` - Dependencies: openrouter, python-dotenv
- `uv.lock` - Locked dependency versions

## Key Features

- **Model/Provider Listing**: List all available models (300+) and providers (69+)
- **Chat Completions**: Test basic chat with any model
- **Streaming**: SSE streaming support for real-time responses
- **Tool Calling**: Function/tool calling capabilities
- **Multi-Model Switching**: Dynamic model selection

## Python Version

This project requires Python 3.13 or higher.

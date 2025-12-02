#!/usr/bin/env python3
"""
OpenRouter API Demo
Non-interactive demonstration of all OpenRouter capabilities.
"""

from openrouter_explorer import OpenRouterExplorer


def main():
    """Run comprehensive demo of all features"""
    print("\n" + "="*80)
    print("OPENROUTER API COMPREHENSIVE DEMO")
    print("="*80)

    explorer = OpenRouterExplorer()

    # 1. List first 10 models
    print("\n\n[1/6] Listing first 10 models...")
    explorer.list_models(limit=10)

    # 2. List providers
    print("\n\n[2/6] Listing providers...")
    explorer.list_providers()

    # 3. Test basic chat
    print("\n\n[3/6] Testing basic chat completion...")
    explorer.test_basic_chat(
        model="openai/gpt-3.5-turbo",
        prompt="Explain what OpenRouter is in one sentence"
    )

    # 4. Test streaming
    print("\n\n[4/6] Testing streaming chat...")
    explorer.test_streaming_chat(
        model="openai/gpt-3.5-turbo",
        prompt="Write a three-line haiku about artificial intelligence"
    )

    # 5. Test with different model
    print("\n\n[5/6] Testing with a different model...")
    explorer.test_basic_chat(
        model="anthropic/claude-3.5-haiku",
        prompt="What makes you special as an AI model? Answer in 2 sentences."
    )

    # 6. Test tool calling
    print("\n\n[6/6] Testing tool/function calling...")
    explorer.test_tool_calling(model="openai/gpt-4o-mini")

    # Summary
    print("\n\n" + "="*80)
    print("DEMO COMPLETE!")
    print("="*80)
    print("\nFeatures successfully demonstrated:")
    print("  ✓ Model listing")
    print("  ✓ Provider listing")
    print("  ✓ Basic chat completion")
    print("  ✓ SSE streaming")
    print("  ✓ Multi-model switching")
    print("  ✓ Tool/function calling")
    print("\nFor interactive exploration, run: uv run python openrouter_explorer.py")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
OpenRouter API Explorer
A minimal CLI tool to explore OpenRouter's API capabilities.
"""

import os
import json
from typing import Optional, List, Dict, Any
from openrouter import OpenRouter
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class OpenRouterExplorer:
    """Explore OpenRouter API capabilities"""

    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY not found in environment")
        self.client = OpenRouter(api_key=api_key)

    def list_models(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """List all available models"""
        print("\n" + "="*80)
        print("LISTING AVAILABLE MODELS")
        print("="*80)

        try:
            # Use the models API endpoint
            response = self.client.models.list()
            models = response.data if hasattr(response, 'data') else []

            if limit:
                models = models[:limit]

            print(f"\nFound {len(models)} models")
            print("-"*80)

            for idx, model in enumerate(models, 1):
                model_id = model.id if hasattr(model, 'id') else str(model)
                name = getattr(model, 'name', 'N/A')
                context_length = getattr(model, 'context_length', 'N/A')

                print(f"\n{idx}. {model_id}")
                print(f"   Name: {name}")
                print(f"   Context Length: {context_length}")

                # Show pricing if available
                if hasattr(model, 'pricing'):
                    pricing = model.pricing
                    prompt = getattr(pricing, 'prompt', 'N/A')
                    completion = getattr(pricing, 'completion', 'N/A')
                    print(f"   Pricing: ${prompt}/prompt, ${completion}/completion")

            return models
        except Exception as e:
            print(f"Error listing models: {e}")
            return []

    def get_zdr_providers(self) -> List[str]:
        """Fetch list of ZDR-compliant provider names"""
        try:
            import urllib.request
            import json
            
            url = "https://openrouter.ai/api/v1/endpoints/zdr"
            with urllib.request.urlopen(url) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode())
                    # Extract unique provider names from the ZDR endpoints list
                    # The endpoint object has a 'provider_name' field
                    zdr_providers = set()
                    for endpoint in data.get('data', []):
                        if 'provider_name' in endpoint:
                            zdr_providers.add(endpoint['provider_name'])
                    return list(zdr_providers)
            return []
        except Exception as e:
            print(f"Error fetching ZDR providers: {e}")
            return []

    def list_providers(self, filter_type: str = "all", detailed: bool = False) -> List[Dict[str, Any]]:
        """
        List available providers with optional filtering
        filter_type: 'all', 'zdr', or 'non-zdr'
        detailed: if True, show detailed information for each provider
        """
        title = "LISTING AVAILABLE PROVIDERS"
        if filter_type == "zdr":
            title += " (ZDR COMPLIANT)"
        elif filter_type == "non-zdr":
            title += " (NON-ZDR COMPLIANT)"

        print("\n" + "="*80)
        print(title)
        print("="*80)

        try:
            response = self.client.providers.list()
            providers = response.data if hasattr(response, 'data') else []

            zdr_provider_names = []
            if filter_type != "all":
                print("\n⏳ Fetching ZDR compliance data...\n")
                zdr_provider_names = self.get_zdr_providers()

                filtered_providers = []
                for provider in providers:
                    # We match by name as that's what's available in the ZDR endpoint
                    name = getattr(provider, 'name', '')
                    is_zdr = name in zdr_provider_names

                    if filter_type == "zdr" and is_zdr:
                        filtered_providers.append(provider)
                    elif filter_type == "non-zdr" and not is_zdr:
                        filtered_providers.append(provider)

                providers = filtered_providers

            print(f"\n📊 Found {len(providers)} provider{'s' if len(providers) != 1 else ''}")
            print("="*80)

            if not providers:
                print("\nNo providers found matching the criteria.")
                return []

            # For detailed view, show full info for each provider
            if detailed:
                for idx, provider in enumerate(providers, 1):
                    self._print_provider_detail(provider, idx, filter_type, zdr_provider_names)
            else:
                # Compact view - show in columns
                print("\n{:<4} {:<30} {:<25} {:<15}".format("#", "Name", "Slug/ID", "Status"))
                print("-"*80)

                for idx, provider in enumerate(providers, 1):
                    name = getattr(provider, 'name', 'N/A')
                    slug = getattr(provider, 'slug', 'N/A')

                    # Check ZDR status if we have the data
                    if zdr_provider_names:
                        is_zdr = name in zdr_provider_names
                        status = "✓ ZDR" if is_zdr else "Standard"
                    else:
                        status = "-"

                    # Truncate long names
                    if len(name) > 28:
                        name = name[:25] + "..."
                    if len(slug) > 23:
                        slug = slug[:20] + "..."

                    print(f"{idx:<4} {name:<30} {slug:<25} {status:<15}")

                print("\n💡 Tip: For detailed provider information, use the detailed view option")

            return providers
        except Exception as e:
            print(f"❌ Error listing providers: {e}")
            return []

    def _print_provider_detail(self, provider, idx: int, filter_type: str, zdr_provider_names: List[str]):
        """Print detailed information for a single provider"""
        print(f"\n{'─'*80}")

        # Header
        name = getattr(provider, 'name', 'Unknown')
        slug = getattr(provider, 'slug', 'N/A')

        # Check ZDR status
        is_zdr = name in zdr_provider_names if zdr_provider_names else None
        zdr_badge = " [ZDR COMPLIANT ✓]" if is_zdr else " [STANDARD]" if is_zdr is not None else ""

        print(f"\n{idx}. {name}{zdr_badge}")
        print(f"   Slug: {slug}")

        # Links section
        links = []
        if hasattr(provider, 'privacy_policy_url') and provider.privacy_policy_url:
            links.append(f"   🔒 Privacy Policy: {provider.privacy_policy_url}")
        if hasattr(provider, 'terms_of_service_url') and provider.terms_of_service_url:
            links.append(f"   📜 Terms of Service: {provider.terms_of_service_url}")
        if hasattr(provider, 'status_page_url') and provider.status_page_url:
            links.append(f"   📊 Status Page: {provider.status_page_url}")

        if links:
            print()
            for link in links:
                print(link)
        else:
            print("   ℹ️  No additional information available")

    def test_basic_chat(self, model: str = "openai/gpt-3.5-turbo",
                       prompt: str = "Say 'Hello from OpenRouter!' in a creative way"):
        """Test basic chat completion"""
        print("\n" + "="*80)
        print(f"TESTING BASIC CHAT - Model: {model}")
        print("="*80)
        print(f"Prompt: {prompt}")
        print("-"*80)

        try:
            response = self.client.chat.send(
                model=model,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            content = response.choices[0].message.content
            print(f"\nResponse:\n{content}")

            # Show metadata
            print("\n" + "-"*80)
            print("Metadata:")
            print(f"  Model: {response.model}")
            print(f"  Usage: {response.usage}")

            return response
        except Exception as e:
            print(f"Error in basic chat: {e}")
            return None

    def test_streaming_chat(self, model: str = "openai/gpt-3.5-turbo",
                          prompt: str = "Write a very short haiku about AI"):
        """Test SSE streaming"""
        print("\n" + "="*80)
        print(f"TESTING STREAMING CHAT - Model: {model}")
        print("="*80)
        print(f"Prompt: {prompt}")
        print("-"*80)
        print("\nStreaming response:")

        try:
            stream = self.client.chat.send(
                model=model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                stream=True
            )

            full_content = ""
            for event in stream:
                if event.choices:
                    delta = event.choices[0].delta
                    if hasattr(delta, 'content') and delta.content:
                        print(delta.content, end='', flush=True)
                        full_content += delta.content

            print("\n" + "-"*80)
            print("Streaming complete!")
            return full_content
        except Exception as e:
            print(f"\nError in streaming chat: {e}")
            return None

    def test_tool_calling(self, model: str = "openai/gpt-4o-mini"):
        """Test function/tool calling capabilities"""
        print("\n" + "="*80)
        print(f"TESTING TOOL CALLING - Model: {model}")
        print("="*80)

        tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_weather",
                    "description": "Get the current weather in a location",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA"
                            },
                            "unit": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The unit of temperature"
                            }
                        },
                        "required": ["location"]
                    }
                }
            }
        ]

        try:
            response = self.client.chat.send(
                model=model,
                messages=[
                    {"role": "user", "content": "What's the weather like in Paris?"}
                ],
                tools=tools
            )

            message = response.choices[0].message
            print(f"\nResponse content: {message.content}")

            if hasattr(message, 'tool_calls') and message.tool_calls:
                print("\nTool calls detected:")
                for tool_call in message.tool_calls:
                    print(f"  Function: {tool_call.function.name}")
                    print(f"  Arguments: {tool_call.function.arguments}")
            else:
                print("\nNo tool calls detected (model may not support tools)")

            return response
        except Exception as e:
            print(f"Error in tool calling test: {e}")
            return None

    def get_model_info(self, model_id: str):
        """Get detailed information about a specific model"""
        print("\n" + "="*80)
        print(f"MODEL INFO: {model_id}")
        print("="*80)

        try:
            # List all models and find the specific one
            response = self.client.models.list()
            models = response.data if hasattr(response, 'data') else []

            # Find the model by ID
            model = None
            for m in models:
                if hasattr(m, 'id') and m.id == model_id:
                    model = m
                    break

            if not model:
                print(f"\n❌ Model '{model_id}' not found.")
                print("💡 Use option 1 or 2 to see available models.")
                return None

            # ========== BASIC INFO ==========
            print("\n📋 BASIC INFORMATION")
            print("-" * 80)
            if hasattr(model, 'name'):
                print(f"Name:         {model.name}")
            if hasattr(model, 'id'):
                print(f"ID:           {model.id}")
            if hasattr(model, 'created'):
                from datetime import datetime
                created_date = datetime.fromtimestamp(model.created).strftime('%Y-%m-%d')
                print(f"Created:      {created_date}")

            # ========== DESCRIPTION ==========
            if hasattr(model, 'description') and model.description:
                print("\n📝 DESCRIPTION")
                print("-" * 80)
                # Word wrap description
                import textwrap
                wrapped = textwrap.fill(model.description, width=78)
                print(wrapped)

            # ========== CAPABILITIES ==========
            print("\n⚙️  CAPABILITIES")
            print("-" * 80)
            if hasattr(model, 'context_length'):
                context = f"{int(model.context_length):,}" if model.context_length else "Unknown"
                print(f"Context Length:        {context} tokens")

            if hasattr(model, 'architecture'):
                arch = model.architecture
                if hasattr(arch, 'modality'):
                    print(f"Modality:              {arch.modality}")
                if hasattr(arch, 'tokenizer'):
                    print(f"Tokenizer:             {arch.tokenizer}")

            if hasattr(model, 'top_provider'):
                provider = model.top_provider
                if hasattr(provider, 'max_completion_tokens'):
                    max_tokens = f"{int(provider.max_completion_tokens):,}" if provider.max_completion_tokens else "Unknown"
                    print(f"Max Completion Tokens: {max_tokens}")
                if hasattr(provider, 'is_moderated'):
                    moderated = "Yes" if provider.is_moderated else "No"
                    print(f"Content Moderation:    {moderated}")

            # ========== PRICING ==========
            if hasattr(model, 'pricing') and model.pricing:
                print("\n💰 PRICING")
                print("-" * 80)
                pricing = model.pricing
                if hasattr(pricing, 'prompt'):
                    prompt_cost = f"${pricing.prompt}" if pricing.prompt else "N/A"
                    print(f"Prompt:                {prompt_cost} per token")
                if hasattr(pricing, 'completion'):
                    completion_cost = f"${pricing.completion}" if pricing.completion else "N/A"
                    print(f"Completion:            {completion_cost} per token")

                # Calculate approximate costs per 1M tokens
                try:
                    if hasattr(pricing, 'prompt') and pricing.prompt:
                        cost_per_1m = float(pricing.prompt) * 1_000_000
                        print(f"\nApproximate Cost (1M prompt tokens):     ${cost_per_1m:.2f}")
                    if hasattr(pricing, 'completion') and pricing.completion:
                        cost_per_1m = float(pricing.completion) * 1_000_000
                        print(f"Approximate Cost (1M completion tokens): ${cost_per_1m:.2f}")
                except (ValueError, TypeError):
                    pass  # Skip if conversion fails

            # ========== SUPPORTED PARAMETERS ==========
            if hasattr(model, 'supported_parameters') and model.supported_parameters:
                print("\n🔧 SUPPORTED PARAMETERS")
                print("-" * 80)
                params = model.supported_parameters

                # Group parameters by category
                control_params = []
                output_params = []
                tool_params = []
                other_params = []

                for param in params:
                    param_str = str(param)
                    if param_str in ['temperature', 'top_p', 'top_k', 'min_p', 'top_a']:
                        control_params.append(param_str)
                    elif param_str in ['frequency_penalty', 'presence_penalty', 'repetition_penalty']:
                        control_params.append(param_str)
                    elif param_str in ['max_tokens', 'stop', 'seed']:
                        output_params.append(param_str)
                    elif param_str in ['logit_bias', 'logprobs', 'top_logprobs']:
                        output_params.append(param_str)
                    elif param_str in ['response_format', 'structured_outputs']:
                        output_params.append(param_str)
                    elif param_str in ['tools', 'tool_choice', 'parallel_tool_calls']:
                        tool_params.append(param_str)
                    elif param_str in ['include_reasoning', 'reasoning', 'web_search_options', 'verbosity']:
                        other_params.append(param_str)
                    else:
                        other_params.append(param_str)

                if control_params:
                    print("\n  Sampling & Control:")
                    for p in control_params:
                        print(f"    ✓ {p}")

                if output_params:
                    print("\n  Output Configuration:")
                    for p in output_params:
                        print(f"    ✓ {p}")

                if tool_params:
                    print("\n  Tool/Function Calling:")
                    for p in tool_params:
                        print(f"    ✓ {p}")

                if other_params:
                    print("\n  Other Features:")
                    for p in other_params:
                        print(f"    ✓ {p}")

            # ========== MODALITY INFO ==========
            if hasattr(model, 'architecture') and model.architecture:
                arch = model.architecture
                has_modality_info = False

                if hasattr(arch, 'input_modalities') and arch.input_modalities:
                    if not has_modality_info:
                        print("\n🎯 MODALITY SUPPORT")
                        print("-" * 80)
                        has_modality_info = True
                    print(f"Input:  {', '.join(arch.input_modalities)}")

                if hasattr(arch, 'output_modalities') and arch.output_modalities:
                    if not has_modality_info:
                        print("\n🎯 MODALITY SUPPORT")
                        print("-" * 80)
                        has_modality_info = True
                    print(f"Output: {', '.join(arch.output_modalities)}")

            print("\n" + "="*80)
            return model

        except Exception as e:
            print(f"❌ Error getting model info: {e}")
            import traceback
            traceback.print_exc()
            return None

    def compare_models_for_text(self, system_prompt: Optional[str] = None,
                               task: Optional[str] = None,
                               text: Optional[str] = None):
        """
        Send text to multiple popular models from different vendors and compare responses.
        All parameters are optional - at least one must be provided.
        """
        print("\n" + "="*80)
        print("MULTI-MODEL TEXT COMPARISON")
        print("="*80)

        # Validate input
        if not any([system_prompt, task, text]):
            print("\n❌ Error: At least one of system_prompt, task, or text must be provided.")
            return []

        # Define models from different vendors (as required)
        models = [
            {"id": "x-ai/grok-4-fast", "vendor": "xAI (Grok 4.1 Fast)"},
            {"id": "google/gemini-3-pro-preview", "vendor": "Google Gemini 3 Pro"},
            {"id": "anthropic/claude-sonnet-4.5", "vendor": "Anthropic Claude Sonnet 4.5"},
            {"id": "deepseek/deepseek-chat-v3.1", "vendor": "DeepSeek v3.1"},
            {"id": "openai/gpt-5.1", "vendor": "OpenAI GPT-5.1"},
            {"id": "qwen/qwen3-max", "vendor": "Qwen 3 Max"},
            {"id": "meta-llama/llama-3.3-70b-instruct", "vendor": "Meta Llama 3.3"},
        ]

        # Construct the user message based on what's provided
        message_parts = []
        if task:
            message_parts.append(f"TASK:\n{task}")
        if text:
            message_parts.append(f"\nTEXT:\n{text}" if task else f"TEXT:\n{text}")

        user_message = "\n".join(message_parts)

        # Build messages array
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_message})

        print("\n📋 Request Configuration:")
        print("-" * 80)
        if system_prompt:
            print(f"System Prompt: {system_prompt[:100]}{'...' if len(system_prompt) > 100 else ''}")
        if task:
            print(f"Task: {task[:100]}{'...' if len(task) > 100 else ''}")
        if text:
            print(f"Text: {text[:100]}{'...' if len(text) > 100 else ''}")
        print(f"\nTesting {len(models)} models from different vendors...")
        print("="*80)

        responses = []

        for idx, model_info in enumerate(models, 1):
            model_id = model_info["id"]
            vendor = model_info["vendor"]

            print(f"\n[{idx}/{len(models)}] Testing {vendor} ({model_id})...")
            print("-" * 80)

            try:
                response = self.client.chat.send(
                    model=model_id,
                    messages=messages
                )

                content = response.choices[0].message.content

                responses.append({
                    "vendor": vendor,
                    "model_id": model_id,
                    "content": content,
                    "success": True,
                    "tokens_used": response.usage.total_tokens if hasattr(response, 'usage') else None
                })

                # Show preview of response
                preview = content[:200] + "..." if len(content) > 200 else content
                print(f"✓ Response received ({len(content)} chars)")
                print(f"Preview: {preview}")

            except Exception as e:
                print(f"❌ Error: {str(e)[:100]}")
                responses.append({
                    "vendor": vendor,
                    "model_id": model_id,
                    "content": None,
                    "success": False,
                    "error": str(e)
                })

        # Display all responses for comparison
        print("\n" + "="*80)
        print("RESULTS - ALL RESPONSES")
        print("="*80)

        for idx, resp in enumerate(responses, 1):
            print(f"\n{'='*80}")
            print(f"[{idx}] {resp['vendor']} - {resp['model_id']}")
            print("="*80)

            if resp['success']:
                print(resp['content'])
                if resp.get('tokens_used'):
                    print(f"\n(Tokens used: {resp['tokens_used']})")
            else:
                print(f"❌ Failed: {resp.get('error', 'Unknown error')}")

        print("\n" + "="*80)
        print(f"Comparison complete: {sum(1 for r in responses if r['success'])}/{len(responses)} models succeeded")
        print("="*80)

        return responses


def show_popular_models():
    """Display popular model IDs with examples"""
    print("\n" + "="*80)
    print("POPULAR MODEL IDs - Use these formats when prompted")
    print("="*80)
    print("\nFormat: provider/model-name")
    print("-"*80)
    print("\n📌 OpenAI Models:")
    print("  • openai/gpt-4o")
    print("  • openai/gpt-4o-mini")
    print("  • openai/gpt-4-turbo")
    print("  • openai/gpt-4")
    print("  • openai/gpt-3.5-turbo")
    print("\n📌 Anthropic Models:")
    print("  • anthropic/claude-3.5-sonnet")
    print("  • anthropic/claude-3.5-haiku")
    print("  • anthropic/claude-3-opus")
    print("\n📌 Google Models:")
    print("  • google/gemini-2.0-flash-exp")
    print("  • google/gemini-pro-1.5")
    print("\n📌 Meta Models:")
    print("  • meta-llama/llama-3.3-70b-instruct")
    print("  • meta-llama/llama-3.1-405b-instruct")
    print("\n📌 Other Popular Models:")
    print("  • deepseek/deepseek-chat")
    print("  • x-ai/grok-2-vision-1212")
    print("  • mistralai/mistral-large")
    print("\n💡 Tip: Use option 1 or 2 to see all available models and their exact IDs")
    print("="*80)


def print_menu():
    """Print interactive menu"""
    print("\n" + "="*80)
    print("OPENROUTER API EXPLORER")
    print("="*80)
    print("\n📋 Models & Providers")
    print("  1. List Models (first 10)")
    print("  2. List All Models")
    print("  3. List Providers (All)")
    print("  4. List Providers (ZDR Compliant)")
    print("  5. List Providers (Non-ZDR Compliant)")
    print("  6. List Providers (Detailed View)")
    print("  7. Show Popular Model IDs")
    print("\n🧪 Testing")
    print("  8. Test Basic Chat (GPT-3.5-turbo)")
    print("  9. Test Basic Chat (Custom Model)")
    print("  10. Test Streaming Chat")
    print("  11. Test Tool Calling")
    print("\n🔍 Information")
    print("  12. Get Model Info")
    print("\n🔥 Multi-Model Comparison")
    print("  13. Compare Responses Across Multiple Models")
    print("\n  0. Exit")
    print("="*80)


def main():
    """Main interactive CLI"""
    explorer = OpenRouterExplorer()

    while True:
        print_menu()
        choice = input("\nEnter your choice (0-13): ").strip()

        if choice == "0":
            print("\nExiting...")
            break

        elif choice == "1":
            explorer.list_models(limit=10)

        elif choice == "2":
            explorer.list_models()

        elif choice == "3":
            explorer.list_providers(filter_type="all")

        elif choice == "4":
            explorer.list_providers(filter_type="zdr")

        elif choice == "5":
            explorer.list_providers(filter_type="non-zdr")

        elif choice == "6":
            print("\n" + "-"*80)
            print("Filter: 1=All, 2=ZDR Compliant, 3=Non-ZDR")
            print("-"*80)
            filter_choice = input("Select filter (or press Enter for All): ").strip()
            filter_map = {"1": "all", "2": "zdr", "3": "non-zdr"}
            filter_type = filter_map.get(filter_choice, "all")
            explorer.list_providers(filter_type=filter_type, detailed=True)

        elif choice == "7":
            show_popular_models()

        elif choice == "8":
            explorer.test_basic_chat()

        elif choice == "9":
            print("\n" + "-"*80)
            print("Model ID Format: provider/model-name")
            print("Examples: openai/gpt-4, anthropic/claude-3.5-sonnet")
            print("(Use option 7 to see more examples)")
            print("-"*80)
            model = input("\nEnter model ID: ").strip()
            prompt = input("Enter prompt: ").strip()
            if model and prompt:
                explorer.test_basic_chat(model=model, prompt=prompt)
            else:
                print("Error: Both model ID and prompt are required.")

        elif choice == "10":
            print("\n" + "-"*80)
            print("Examples: openai/gpt-3.5-turbo, anthropic/claude-3.5-haiku")
            print("-"*80)
            model = input("\nEnter model ID (or press Enter for openai/gpt-3.5-turbo): ").strip()
            prompt = input("Enter prompt (or press Enter for default): ").strip()
            explorer.test_streaming_chat(
                model=model if model else "openai/gpt-3.5-turbo",
                prompt=prompt if prompt else "Write a very short haiku about AI"
            )

        elif choice == "11":
            print("\n" + "-"*80)
            print("Tool calling works with: openai/gpt-4o-mini, openai/gpt-4, etc.")
            print("-"*80)
            model = input("\nEnter model ID (or press Enter for openai/gpt-4o-mini): ").strip()
            explorer.test_tool_calling(model=model if model else "openai/gpt-4o-mini")

        elif choice == "12":
            print("\n" + "-"*80)
            print("Examples: openai/gpt-4, anthropic/claude-3.5-sonnet")
            print("-"*80)
            model_id = input("\nEnter model ID: ").strip()
            if model_id:
                explorer.get_model_info(model_id)
            else:
                print("Error: Model ID is required.")

        elif choice == "13":
            print("\n" + "-"*80)
            print("Multi-Model Text Comparison")
            print("-"*80)
            print("Choose input method:")
            print("  1. Manual input (for short text)")
            print("  2. Load from file (recommended for long text)")
            print("  3. Use system editor (opens default editor)")
            print("-"*80)

            input_method = input("\nSelect input method (1-3, or CANCEL): ").strip()
            if input_method.upper() == "CANCEL":
                print("\n❌ Operation cancelled.")
                continue

            try:
                system_prompt = None
                task = None
                text = None

                if input_method == "1":
                    # Manual input
                    print("\n" + "-"*80)
                    print("Enter your inputs below (press Enter to skip any field)")
                    print("At least one field must be provided.")
                    print("💡 Tip: Type 'CANCEL' at any prompt to cancel")
                    print("-"*80)

                    system_prompt = input("\nSystem Prompt (optional): ").strip()
                    if system_prompt.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    task = input("Task (optional): ").strip()
                    if task.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    print("\nText (optional, multi-line supported):")
                    print("(Enter your text, then press Enter twice to finish)")
                    print("(Type 'CANCEL' on a new line to cancel)")
                    text_lines = []
                    empty_count = 0
                    while empty_count < 2:
                        line = input()
                        if line.strip().upper() == "CANCEL":
                            print("\n❌ Operation cancelled.")
                            text_lines = []
                            break
                        if line.strip():
                            text_lines.append(line)
                            empty_count = 0
                        else:
                            empty_count += 1

                    if not text_lines and empty_count == 0:
                        continue

                    text = "\n".join(text_lines).strip()

                elif input_method == "2":
                    # File input
                    print("\n" + "-"*80)
                    print("Load from file")
                    print("-"*80)

                    system_prompt = input("\nSystem Prompt (optional): ").strip()
                    if system_prompt.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    task = input("Task (optional): ").strip()
                    if task.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    file_path = input("\nText file path (or CANCEL): ").strip()
                    if file_path.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    if file_path:
                        try:
                            # Expand user path
                            import os
                            file_path = os.path.expanduser(file_path)

                            with open(file_path, 'r', encoding='utf-8') as f:
                                text = f.read().strip()
                            print(f"✓ Loaded {len(text)} characters from file")
                        except FileNotFoundError:
                            print(f"\n❌ Error: File not found: {file_path}")
                            continue
                        except Exception as e:
                            print(f"\n❌ Error reading file: {e}")
                            continue

                elif input_method == "3":
                    # Editor input
                    import tempfile
                    import subprocess
                    import os

                    print("\n" + "-"*80)
                    print("Use system editor")
                    print("-"*80)

                    system_prompt = input("\nSystem Prompt (optional): ").strip()
                    if system_prompt.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    task = input("Task (optional): ").strip()
                    if task.upper() == "CANCEL":
                        print("\n❌ Operation cancelled.")
                        continue

                    print("\nOpening editor for text input...")
                    print("(Save and close the editor when done)")

                    # Create a temporary file
                    with tempfile.NamedTemporaryFile(mode='w+', suffix='.txt', delete=False) as tmp:
                        tmp.write("# Enter your text below (delete this line)\n\n")
                        tmp_path = tmp.name

                    try:
                        # Get editor from environment or use default
                        editor = os.environ.get('EDITOR', 'nano')
                        subprocess.call([editor, tmp_path])

                        # Read the content
                        with open(tmp_path, 'r', encoding='utf-8') as f:
                            text = f.read()

                        # Remove the instruction line if it's still there
                        if text.startswith("# Enter your text below"):
                            lines = text.split('\n', 1)
                            text = lines[1] if len(lines) > 1 else ""

                        text = text.strip()

                        if text:
                            print(f"✓ Loaded {len(text)} characters from editor")
                        else:
                            print("⚠ No text entered in editor")
                    finally:
                        # Clean up temp file
                        try:
                            os.unlink(tmp_path)
                        except:
                            pass
                else:
                    print("\n❌ Invalid input method.")
                    continue

                # Convert empty strings to None
                system_prompt = system_prompt if system_prompt else None
                task = task if task else None
                text = text if text else None

                if any([system_prompt, task, text]):
                    explorer.compare_models_for_text(
                        system_prompt=system_prompt,
                        task=task,
                        text=text
                    )
                else:
                    print("\n❌ Error: At least one field must be provided.")

            except KeyboardInterrupt:
                print("\n\n❌ Operation cancelled by user (Ctrl+C).")
                continue

        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

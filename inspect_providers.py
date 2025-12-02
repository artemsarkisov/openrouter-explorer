import os
from openrouter import OpenRouter
from dotenv import load_dotenv
import json

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
client = OpenRouter(api_key=api_key)

print("--- PROVIDERS ---")
response = client.providers.list()
providers = response.data
if providers:
    # Print raw dict of first provider
    print(f"First provider dict: {providers[0].__dict__}")

print("\n--- MODELS ---")
response = client.models.list()
models = response.data
if models:
    # Print raw dict of first model
    print(f"First model dict keys: {models[0].__dict__.keys()}")
    # Check for data_collection or similar in top_provider
    if hasattr(models[0], 'top_provider'):
        print(f"Top provider: {models[0].top_provider}")
        try:
            print(f"Top provider dict: {models[0].top_provider.__dict__}")
        except:
            pass

from openrouter_explorer import OpenRouterExplorer

explorer = OpenRouterExplorer()
zdr_providers = explorer.list_providers(filter_type="zdr")
print(f"Count: {len(zdr_providers)}")
if zdr_providers:
    print(f"First item type: {type(zdr_providers[0])}")
    print(f"First item dir: {dir(zdr_providers[0])}")
    print(f"First item dict: {zdr_providers[0].__dict__}")

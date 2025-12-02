from openrouter_explorer import OpenRouterExplorer

explorer = OpenRouterExplorer()

print("--- TESTING ALL PROVIDERS ---")
all_providers = explorer.list_providers(filter_type="all")
print(f"Total providers: {len(all_providers)}")

print("\n--- TESTING ZDR PROVIDERS ---")
zdr_providers = explorer.list_providers(filter_type="zdr")
print(f"ZDR providers: {len(zdr_providers)}")

print("\n--- TESTING NON-ZDR PROVIDERS ---")
non_zdr_providers = explorer.list_providers(filter_type="non-zdr")
print(f"Non-ZDR providers: {len(non_zdr_providers)}")

# Verification logic
if len(all_providers) == len(zdr_providers) + len(non_zdr_providers):
    print("\n✅ Verification SUCCESS: Total providers matches sum of ZDR and Non-ZDR.")
else:
    print(f"\n❌ Verification FAILED: Total ({len(all_providers)}) != ZDR ({len(zdr_providers)}) + Non-ZDR ({len(non_zdr_providers)})")

# Print some ZDR examples to verify
print("\nZDR Examples:")
for p in zdr_providers[:5]:
    print(f"- {p.name}")

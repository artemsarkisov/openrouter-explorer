#!/usr/bin/env python3
"""
Test script for multi-model comparison functionality
Uses the example from INSTRUCTION 3.md
"""

from openrouter_explorer import OpenRouterExplorer

def test_linkedin_post():
    """Test the multi-model comparison with the LinkedIn post example"""

    explorer = OpenRouterExplorer()

    # Example from INSTRUCTION 3.md
    task = """My product team - JetBrains AI Platform - has just (finally) added a new model provider - xAI - making all its Grok models available to the internal product teams (developers), as well as for end JetBrains users thru the AI Assistant in JetBrains IDEs. I wanna share that I'm proud of it and it feels cool to be on the team that had to deal with all the tech design, org and legal changes to have xAI as a direct partner.

Create an energizing text post that I could share on LinkedIn. Don't add any other text, just return the actual message I could share on LinkedIn."""

    # Call the multi-model comparison
    responses = explorer.compare_models_for_text(
        task=task
    )

    print("\n\n" + "="*80)
    print("TEST COMPLETE")
    print("="*80)
    print(f"\nSuccessfully received {sum(1 for r in responses if r['success'])} out of {len(responses)} responses.")
    print("\nYou can now review all the responses above and choose the best one for your LinkedIn post!")


if __name__ == "__main__":
    test_linkedin_post()

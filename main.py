#!/usr/bin/env python3
"""
Simple Linkup Web Search Script
"""

import os
from linkup import LinkupClient

# Get API key from environment variable
# Set it in terminal: export LINKUP_API_KEY="your_key_here"
api_key = os.getenv("LINKUP_API_KEY")

if not api_key:
    print("ERROR: LINKUP_API_KEY environment variable is not set!")
    print('Set it with: export LINKUP_API_KEY="your_key_here"')
    exit(1)

# Initialize the Linkup client
client = LinkupClient(api_key=api_key)

# Perform a search
response = client.search(
    query="Can you give me the main Linkup competitors and thei ARR, market cap and website? Please give me a detailed answer with sources.",
    depth="standard",  # Options: "standard" or "deep"
    output_type="sourcedAnswer",  # Options: "searchResults", "sourcedAnswer", or "structured"
)

# Print the results
print("\n" + "=" * 60)
print("ANSWER:")
print("=" * 60)
print(response.answer)

print("\n" + "=" * 60)
print(f"SOURCES ({len(response.sources)}):")
print("=" * 60)
for i, source in enumerate(response.sources, 1):
    print(f"\n{i}. {source.name}")
    print(f"   {source.url}")

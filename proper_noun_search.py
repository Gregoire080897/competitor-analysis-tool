#!/usr/bin/env python3
"""
Proper Noun Search with Disambiguation
---------------------------------------
This script performs intelligent searches about companies/people by using 
their website/LinkedIn to gather disambiguating context first.

Two-step process:
1. Search the specific domain to gather identifying context
2. Use that context to enhance the main search query
"""

import os
from urllib.parse import urlparse
from linkup import LinkupClient


def extract_domain(url: str) -> str:
    """
    Extract the domain name from a URL.
    
    Args:
        url: Full URL (e.g., "https://www.linkup.so/about")
    
    Returns:
        Clean domain name (e.g., "linkup.so")
    """
    parsed = urlparse(url)
    domain = parsed.netloc or parsed.path
    
    # Remove 'www.' prefix if present
    if domain.startswith('www.'):
        domain = domain[4:]
    
    return domain


def contextualized_search(
    client: LinkupClient,
    query: str,
    entity_name: str,
    entity_url: str,
    depth: str = "standard",
    exclude_domains: list[str] = None
):
    """
    Perform a two-step search with proper noun disambiguation.
    
    Step 1: Search on the specific domain to gather identifying context
    Step 2: Use that context to enhance the main query for better results
    
    Args:
        client: LinkupClient instance
        query: The main search query
        entity_name: Name of the company/person (e.g., "Linkup")
        entity_url: URL to disambiguate (e.g., "https://linkup.so")
        depth: Search depth - "standard" or "deep"
        exclude_domains: Optional list of domains to exclude from search results
    
    Returns:
        Final search response with answer and sources
    """
    
    # Extract domain from URL
    domain = extract_domain(entity_url)
    
    # Step 1: Context gathering
    print("\n" + "=" * 70)
    print("STEP 1: Gathering context from specific domain")
    print("=" * 70)
    print(f"Entity: {entity_name}")
    print(f"Domain: {domain}")
    print(f"Searching on {domain} only...")
    
    context_query = f"""List key information about {entity_name}, especially:
1. Industry
2. Country
3. Key Products
4. Vision
5. Size
6. Main customers"""
    
    context_response = client.search(
        query=context_query,
        depth="standard",
        output_type="sourcedAnswer",
        include_domains=[domain]
    )
    
    context_info = context_response.answer
    print(f"\n✓ Context gathered ({len(context_info)} characters)")
    print(f"Preview: {context_info[:150]}...")
    
    # Step 2: Enhanced main search
    print("\n" + "=" * 70)
    print("STEP 2: Performing enhanced search with context")
    print("=" * 70)
    print("Running main query with context...")
    
    # Combine original query with gathered context
    enhanced_query = f"{query}\n\nContext about {entity_name}: {context_info}"
    
    final_response = client.search(
        query=enhanced_query,
        depth=depth,
        output_type="sourcedAnswer",
        exclude_domains=exclude_domains if exclude_domains else None
    )
    
    print("✓ Search completed!")
    
    return final_response


def print_results(response):
    """
    Print search results in a formatted way.
    
    Args:
        response: LinkupSourcedAnswer object with answer and sources
    """
    print("\n" + "=" * 70)
    print("ANSWER:")
    print("=" * 70)
    print(response.answer)
    
    print("\n" + "=" * 70)
    print(f"SOURCES ({len(response.sources)}):")
    print("=" * 70)
    
    for i, source in enumerate(response.sources, 1):
        print(f"\n{i}. {source.name}")
        print(f"   URL: {source.url}")
        if source.snippet:
            print(f"   Snippet: {source.snippet[:100]}...")


def main():
    """Main function to run the proper noun search with user input."""
    
    # Check if API key is set
    api_key = os.getenv("LINKUP_API_KEY")
    if not api_key:
        print("ERROR: LINKUP_API_KEY environment variable is not set!")
        print('Set it with: export LINKUP_API_KEY="your_key_here"')
        exit(1)
    
    # Initialize the Linkup client
    print("Initializing Linkup client...")
    client = LinkupClient(api_key=api_key)
    print("✓ Client initialized successfully!")
    
    print("\n" + "=" * 70)
    print("COMPETITOR ANALYSIS TOOL")
    print("=" * 70)
    print("This tool identifies the top 10 direct competitors of a company")
    print("by analyzing independent data from their official website.\n")
    
    # Get company website URL
    entity_url = input("Enter the company website URL: ").strip()
    if not entity_url:
        print("Error: URL cannot be empty.")
        exit(1)
    
    # Add https:// if not present
    if not entity_url.startswith(('http://', 'https://')):
        entity_url = 'https://' + entity_url
    
    # Auto-extract entity name from domain
    domain = extract_domain(entity_url)
    entity_name = domain.split('.')[0].capitalize()
    print(f"Analyzing: {entity_name}")
    
    # Hardcoded query for competitor analysis
    query = """Identify the top 10 direct competitors of the target company in the same country via independent similarity analysis. Do not use or derive ordering from any third-party rankings, listicles, directories, review sites, or comparison pages.
Return the results strictly in the following JSON array format, one object per competitor:
[
{
"competitor_name": "string",
"annual_revenue": "number or "unknown" (state currency and period if known, e.g., "USD FY2024")",
"market_share": "number or "unknown" (as % in the specified country/segment; cite scope, e.g., "FR SMB" if known)",
"key_differences": "string (1–3 concise sentences comparing to the target: product focus, ICP, pricing/GTM, notable features)"
}
]
Rules for data:
If precise annual_revenue or market_share cannot be reliably established from primary sources or reputable reporting, use "unknown" and avoid estimates from listicles or scraped aggregators.
When revenue figures are global vs. country-specific, prefer country-specific; otherwise return global and label it clearly in the string (e.g., "EUR global FY2023").
Market share must refer to the same country and relevant segment; if uncertain, return "unknown".
Base key_differences on primary sources (company sites, docs, press releases) and reputable reporting; avoid marketing hyperbole."""
    
    # Set search depth to standard
    depth = "standard"
    
    # Domains to exclude from search results
    # Add domains you want to exclude here, e.g., ["reddit.com", "quora.com"]
    exclude_domains = ["g2.com", "cbinsights.com", "tracxn.com", "growjo.com", "zoominfo.com"]
    
    # Perform the contextualized search
    response = contextualized_search(
        client=client,
        query=query,
        entity_name=entity_name,
        entity_url=entity_url,
        depth=depth,
        exclude_domains=exclude_domains
    )
    
    # Print the results
    print_results(response)


if __name__ == "__main__":
    main()


#!/usr/bin/env python3
"""
Competitor Analysis Tool - Streamlit Web Interface
--------------------------------------------------
A shareable web app that identifies top 10 competitors of any company
using intelligent web search and analysis.
"""

import streamlit as st
import json
import re
from linkup import LinkupClient
from proper_noun_search import extract_domain, contextualized_search

# Page configuration
st.set_page_config(
    page_title="Competitor Analysis Tool",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
    }
    .stAlert {
        margin-top: 1rem;
    }
    
    /* Competitor Card Styles */
    .competitor-card {
        background-color: rgba(240, 242, 246, 0.5);
        border: 1px solid rgba(0, 0, 0, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: all 0.2s ease;
    }
    
    .competitor-card:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        border-color: rgba(0, 0, 0, 0.2);
    }
    
    /* Dark mode support */
    @media (prefers-color-scheme: dark) {
        .competitor-card {
            background-color: rgba(38, 39, 48, 0.5);
            border-color: rgba(255, 255, 255, 0.1);
        }
        .competitor-card:hover {
            border-color: rgba(255, 255, 255, 0.2);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        }
        .meta-badge {
            background-color: rgba(255, 255, 255, 0.1) !important;
            color: rgba(255, 255, 255, 0.9) !important;
        }
    }
    
    /* Title styling */
    .competitor-title {
        font-size: 1.4rem;
        font-weight: 600;
        margin: 0 0 1rem 0;
        color: #1f2937;
        line-height: 1.3;
    }
    
    @media (prefers-color-scheme: dark) {
        .competitor-title {
            color: #f9fafb;
        }
    }
    
    /* Metadata badges */
    .meta-row {
        display: flex;
        gap: 0.75rem;
        margin-bottom: 1rem;
        flex-wrap: wrap;
    }
    
    .meta-badge {
        display: inline-flex;
        align-items: center;
        background-color: rgba(59, 130, 246, 0.1);
        color: #1e40af;
        padding: 0.4rem 0.75rem;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: 500;
        white-space: nowrap;
    }
    
    .meta-badge-label {
        opacity: 0.7;
        margin-right: 0.4rem;
    }
    
    .meta-badge-unknown {
        background-color: rgba(156, 163, 175, 0.1);
        color: #6b7280;
    }
    
    /* Bullet points */
    .key-differences {
        margin-top: 1rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(0, 0, 0, 0.08);
    }
    
    @media (prefers-color-scheme: dark) {
        .key-differences {
            border-top-color: rgba(255, 255, 255, 0.08);
        }
    }
    
    .key-differences ul {
        margin: 0.5rem 0 0 0;
        padding-left: 1.25rem;
        list-style: none;
    }
    
    .key-differences li {
        margin-bottom: 0.5rem;
        line-height: 1.6;
        color: #4b5563;
        position: relative;
        padding-left: 0.5rem;
    }
    
    @media (prefers-color-scheme: dark) {
        .key-differences li {
            color: #d1d5db;
        }
    }
    
    .key-differences li:before {
        content: "•";
        position: absolute;
        left: -0.75rem;
        color: #3b82f6;
        font-weight: bold;
    }
    
    .keyword {
        font-weight: 600;
        color: #1f2937;
    }
    
    @media (prefers-color-scheme: dark) {
        .keyword {
            color: #f3f4f6;
        }
    }
    
    /* Rank badge */
    .rank-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 2rem;
        height: 2rem;
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border-radius: 8px;
        font-weight: 700;
        font-size: 1rem;
        margin-right: 0.75rem;
        flex-shrink: 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False
if 'results' not in st.session_state:
    st.session_state.results = None
if 'company_name' not in st.session_state:
    st.session_state.company_name = None


def get_api_key():
    """Get API key from Streamlit secrets or environment variable."""
    try:
        return st.secrets["LINKUP_API_KEY"]
    except:
        import os
        return os.getenv("LINKUP_API_KEY")


def parse_json_from_answer(answer: str):
    """
    Extract and parse JSON array from the answer text.
    
    Args:
        answer: The answer text that may contain JSON
    
    Returns:
        Parsed JSON array or None if parsing fails
    """
    # Try to find JSON array in the text
    json_match = re.search(r'\[[\s\S]*\]', answer)
    if json_match:
        try:
            return json.loads(json_match.group())
        except json.JSONDecodeError:
            pass
    
    # If direct parsing fails, try to clean and parse
    try:
        # Remove markdown code blocks if present
        cleaned = re.sub(r'```json\s*|\s*```', '', answer)
        return json.loads(cleaned)
    except:
        return None


def parse_key_differences(text: str) -> list:
    """
    Parse key differences text into simple bullet points.
    
    Args:
        text: The key differences text
    
    Returns:
        List of simple text bullets (no HTML)
    """
    if not text or text.lower() in ['n/a', 'unknown', 'none']:
        return ['No detailed comparison available']
    
    # Split by common sentence delimiters
    sentences = re.split(r'[.;]\s+', text.strip())
    bullets = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence and len(sentence) > 10:  # Skip very short fragments
            bullets.append(sentence)
    
    return bullets[:4]  # Limit to 4 bullets


def format_metadata_value(value: str, is_revenue: bool = False) -> tuple:
    """
    Format metadata value and determine if it's unknown.
    
    Args:
        value: The metadata value
        is_revenue: Whether this is a revenue field
    
    Returns:
        Tuple of (formatted_value, is_unknown)
    """
    if not value or value.lower() in ['unknown', 'n/a', 'none', 'null']:
        return ('—', True)
    
    # Clean up the value
    value = value.strip().strip('"')
    return (value, False)


def render_competitor_card(rank: int, competitor: dict):
    """
    Render a single competitor card using Streamlit native components.
    
    Args:
        rank: The competitor's rank (1-10)
        competitor: Dictionary with competitor_name, annual_revenue, market_share, key_differences
    """
    name = competitor.get('competitor_name', 'Unknown Company')
    revenue_raw = competitor.get('annual_revenue', 'unknown')
    market_share_raw = competitor.get('market_share', 'unknown')
    key_diff_raw = competitor.get('key_differences', '')
    
    # Format metadata
    revenue, revenue_unknown = format_metadata_value(revenue_raw, is_revenue=True)
    market_share, ms_unknown = format_metadata_value(market_share_raw)
    
    # Parse key differences into bullets
    bullets = parse_key_differences(key_diff_raw)
    
    # Create a container with custom styling
    with st.container():
        # Add some custom CSS for this card only
        st.markdown(f"""
        <div style="
            background-color: rgba(240, 242, 246, 0.5);
            border: 1px solid rgba(0, 0, 0, 0.1);
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
        ">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                <div style="
                    width: 2.5rem;
                    height: 2.5rem;
                    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
                    color: white;
                    border-radius: 8px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-weight: 700;
                    font-size: 1.2rem;
                    margin-right: 1rem;
                ">{rank}</div>
                <h3 style="margin: 0; font-size: 1.5rem;">{name}</h3>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Use Streamlit columns for metadata
        col1, col2 = st.columns(2)
        with col1:
            if revenue_unknown:
                st.markdown(f"**💰 Revenue:** {revenue}")
            else:
                st.markdown(f"**💰 Revenue:** `{revenue}`")
        
        with col2:
            if ms_unknown:
                st.markdown(f"**📊 Market Share:** {market_share}")
            else:
                st.markdown(f"**📊 Market Share:** `{market_share}`")
        
        # Key differences as native markdown
        st.markdown("**🔍 Key Differences:**")
        for bullet in bullets:
            st.markdown(f"- {bullet}")
        
        # Divider between cards
        st.markdown("<br>", unsafe_allow_html=True)


def run_analysis(company_url: str):
    """
    Run the competitor analysis for a given company URL.
    
    Args:
        company_url: The company's website URL
    
    Returns:
        Analysis results or None if error
    """
    try:
        # Get API key
        api_key = get_api_key()
        if not api_key:
            st.error("⚠️ LINKUP_API_KEY not found. Please configure it in Streamlit secrets.")
            return None
        
        # Initialize client
        client = LinkupClient(api_key=api_key)
        
        # Add https:// if not present
        if not company_url.startswith(('http://', 'https://')):
            company_url = 'https://' + company_url
        
        # Extract company name
        domain = extract_domain(company_url)
        entity_name = domain.split('.')[0].capitalize()
        st.session_state.company_name = entity_name
        
        # The competitor analysis query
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
        
        # Domains to exclude
        exclude_domains = ["g2.com", "cbinsights.com", "tracxn.com", "growjo.com", "zoominfo.com"]
        
        # Run the contextualized search (silently - no print statements in Streamlit)
        with st.spinner(f"🔍 Step 1: Gathering context from {domain}..."):
            # We'll call the function but suppress its print output for cleaner UI
            response = contextualized_search(
                client=client,
                query=query,
                entity_name=entity_name,
                entity_url=company_url,
                depth="standard",
                exclude_domains=exclude_domains
            )
        
        return response
        
    except Exception as e:
        st.error(f"❌ Error during analysis: {str(e)}")
        return None


# Main app UI
st.markdown("<div class='main-header'><h1>🎯 Competitor Analysis Tool</h1></div>", unsafe_allow_html=True)

st.markdown("""
<p style='text-align: center; font-size: 1.1rem; color: #666;'>
Identify the top 10 direct competitors of any company using AI-powered web search
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Input section
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    company_url = st.text_input(
        "Enter Company Website URL",
        placeholder="e.g., linkup.so or https://www.company.com",
        help="Enter the company's official website"
    )
    
    analyze_button = st.button("🚀 Analyze Competitors", type="primary", use_container_width=True)

# Run analysis when button is clicked
if analyze_button and company_url:
    with st.spinner("⏳ Analyzing competitors... This may take 1-2 minutes."):
        results = run_analysis(company_url)
        
        if results:
            st.session_state.results = results
            st.session_state.analysis_complete = True
            st.rerun()

# Display results if analysis is complete
if st.session_state.analysis_complete and st.session_state.results:
    st.markdown("---")
    st.success(f"✅ Analysis complete for **{st.session_state.company_name}**!")
    
    # Display the full answer
    with st.expander("📄 View Full Analysis", expanded=False):
        st.markdown(st.session_state.results.answer)
    
    # Try to parse JSON from answer
    competitors_data = parse_json_from_answer(st.session_state.results.answer)
    
    if competitors_data and isinstance(competitors_data, list):
        st.subheader(f"🏆 Top {len(competitors_data)} Competitors")
        st.markdown("")  # Add spacing
        
        # Display each competitor using the card renderer
        for i, competitor in enumerate(competitors_data, 1):
            render_competitor_card(rank=i, competitor=competitor)
        
        # Download section
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.download_button(
                label="📥 Download Results as JSON",
                data=json.dumps(competitors_data, indent=2),
                file_name=f"{st.session_state.company_name}_competitors.json",
                mime="application/json",
                use_container_width=True
            )
    else:
        st.warning("⚠️ Could not parse competitor data into structured format. View the full analysis above.")
    
    # Display sources
    if st.session_state.results.sources:
        with st.expander(f"🔗 View Sources ({len(st.session_state.results.sources)})"):
            for i, source in enumerate(st.session_state.results.sources, 1):
                st.markdown(f"**{i}. [{source.name}]({source.url})**")
                if source.snippet:
                    st.caption(source.snippet[:200] + "...")
    
    # Reset button
    if st.button("🔄 Analyze Another Company"):
        st.session_state.analysis_complete = False
        st.session_state.results = None
        st.session_state.company_name = None
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p>Powered by <a href='https://linkup.so' target='_blank'>Linkup</a> • Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)


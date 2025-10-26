# 🎯 Competitor Analysis Tool

An AI-powered tool that identifies the top 10 direct competitors of any company using intelligent web search and analysis powered by [Linkup](https://linkup.so).

## ✨ Features

- 🔍 **Two-step intelligent search** - First gathers context from the company's website, then performs enhanced competitor analysis
- 🌐 **Web interface** - Beautiful Streamlit UI that's shareable online
- 💻 **CLI interface** - Command-line tool for terminal users
- 📊 **Structured output** - Returns competitor data with revenue, market share, and key differences
- 🎯 **Smart filtering** - Excludes ranking sites and aggregators for more reliable data
- 📥 **Export options** - Download results as JSON

## 🚀 Quick Start

### Option 1: Web Interface (Recommended)

```bash
# 1. Set up your API key
export LINKUP_API_KEY="your_api_key_here"
./setup_secrets.sh

# 2. Install dependencies
source venv/bin/activate
pip install -r requirements.txt

# 3. Run the web app
streamlit run streamlit_app.py
```

Your browser will open to `http://localhost:8501` - just enter a company URL and analyze!

### Option 2: Command Line Interface

```bash
# 1. Set up environment
source venv/bin/activate
export LINKUP_API_KEY="your_api_key_here"

# 2. Run the CLI tool
python proper_noun_search.py
```

Follow the interactive prompts to analyze competitors.

## 📖 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Get running in 3 minutes
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Deploy to Streamlit Cloud for public sharing
- **[API Documentation](https://docs.linkup.so)** - Linkup SDK reference

## 🏗️ How It Works

### Two-Step Analysis Process

**Step 1: Context Gathering**
- Searches the company's official website
- Extracts key information: industry, country, products, vision, size, customers
- Uses `include_domains` to focus only on official sources

**Step 2: Enhanced Competitor Search**
- Combines your query with the gathered context
- Performs intelligent similarity analysis
- Excludes ranking sites (g2.com, cbinsights.com, etc.)
- Returns structured competitor data

### Example Output

```json
[
  {
    "competitor_name": "Company XYZ",
    "annual_revenue": "50M USD FY2024",
    "market_share": "15% (FR B2B SaaS)",
    "key_differences": "Focus on enterprise vs. SMB. Higher price point. More customization options."
  }
]
```

## 📁 Project Structure

```
├── streamlit_app.py           # Web interface (NEW!)
├── proper_noun_search.py      # CLI tool with core logic
├── main.py                     # Simple search example
├── requirements.txt            # Python dependencies
├── setup_secrets.sh            # Quick API key setup script
├── .streamlit/
│   └── secrets.toml.example   # Configuration template
├── QUICKSTART.md               # Quick start guide
├── DEPLOYMENT.md               # Deployment instructions
└── README.md                   # This file
```

## 🌐 Deploy & Share

Deploy to Streamlit Cloud to get a public URL anyone can access:

1. Push to GitHub
2. Connect to [Streamlit Cloud](https://share.streamlit.io) (free)
3. Add your API key as a secret
4. Get URL like: `https://yourapp.streamlit.app`

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 🔧 Configuration

### Excluded Domains

The tool automatically excludes these domains for better data quality:
- g2.com
- cbinsights.com
- tracxn.com
- growjo.com
- zoominfo.com

Edit `proper_noun_search.py` or `streamlit_app.py` to customize.

### Search Query

The competitor analysis query is optimized for:
- Independent similarity analysis (no third-party rankings)
- Country-specific results
- Primary source verification
- Structured JSON output

## 🛠️ Requirements

- Python 3.10+
- Linkup API key ([get one here](https://linkup.so))
- Dependencies: linkup-sdk, streamlit, httpx, pydantic

## 💡 Use Cases

- **Market Research** - Identify competitors for target companies
- **Due Diligence** - Competitive landscape analysis
- **Sales Intelligence** - Understand competitive positioning
- **Product Strategy** - Analyze competitor offerings

## 🤝 Contributing

This is a personal project, but suggestions and improvements are welcome!

## 📄 License

MIT License - feel free to use and modify for your needs.

## 🆘 Support

- **Linkup Issues**: [docs.linkup.so](https://docs.linkup.so)
- **Streamlit Issues**: [docs.streamlit.io](https://docs.streamlit.io)

---

**Built with ❤️ using [Linkup](https://linkup.so) and [Streamlit](https://streamlit.io)**

#!/bin/bash
# Quick setup script for Streamlit secrets

echo "🔧 Setting up Streamlit secrets..."
echo ""

# Check if API key is already in environment
if [ -n "$LINKUP_API_KEY" ]; then
    echo "✓ Found LINKUP_API_KEY in environment: ${LINKUP_API_KEY:0:10}..."
    echo ""
    echo "Creating .streamlit/secrets.toml with your API key..."
    
    mkdir -p .streamlit
    cat > .streamlit/secrets.toml << EOF
# Streamlit Secrets Configuration
# This file is gitignored and will not be committed

# Linkup API Key
LINKUP_API_KEY = "$LINKUP_API_KEY"
EOF
    
    echo "✅ Done! Your API key has been saved to .streamlit/secrets.toml"
    echo ""
    echo "You can now run: streamlit run streamlit_app.py"
else
    echo "⚠️  LINKUP_API_KEY not found in environment"
    echo ""
    echo "Please set it first:"
    echo '  export LINKUP_API_KEY="your_api_key_here"'
    echo ""
    echo "Then run this script again."
    exit 1
fi


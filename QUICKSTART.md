# ⚡ Quick Start Guide

Get your Competitor Analysis Tool running in 3 minutes!

## 🚀 Local Testing (Fastest Way to Try It)

### 1. Set Up Your API Key

```bash
# Copy the example secrets file
cp .streamlit/secrets.toml.example .streamlit/secrets.toml

# Edit the file and add your API key
# Change "your_api_key_here" to your actual Linkup API key
```

Or use an environment variable:
```bash
export LINKUP_API_KEY="your_api_key_here"
```

### 2. Install Streamlit

```bash
# Activate your virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the App

```bash
streamlit run streamlit_app.py
```

🎉 **That's it!** Your browser will open to `http://localhost:8501`

---

## 🌐 Deploy Online (Get a Shareable URL)

See the full [DEPLOYMENT.md](DEPLOYMENT.md) guide for step-by-step instructions to deploy to Streamlit Cloud.

**Quick summary:**
1. Push code to GitHub
2. Connect to Streamlit Cloud (free)
3. Add your API key as a secret
4. Get a shareable URL like: `https://yourapp.streamlit.app`

---

## 🎯 How to Use

1. **Enter a company website** (e.g., `linkup.so` or `https://www.apple.com`)
2. **Click "Analyze Competitors"**
3. **Wait 1-2 minutes** for the analysis
4. **View results** in a nice table format
5. **Download JSON** if you need the raw data

---

## 📁 Project Structure

```
Linkup-Test/
├── streamlit_app.py          # Web interface (new!)
├── proper_noun_search.py     # CLI tool (original)
├── main.py                    # Simple search example
├── requirements.txt           # Python dependencies
├── .streamlit/
│   └── secrets.toml.example  # API key configuration template
├── DEPLOYMENT.md              # Full deployment guide
└── QUICKSTART.md              # This file
```

---

## 💡 Two Ways to Run

### 🌐 Web Interface (Streamlit)
```bash
streamlit run streamlit_app.py
```
- Beautiful UI
- Shareable URL when deployed
- Great for non-technical users

### 💻 Command Line (CLI)
```bash
python proper_noun_search.py
```
- Interactive prompts
- Direct terminal output
- Good for automation/scripts

Both use the same analysis logic!

---

## 🆘 Troubleshooting

**"LINKUP_API_KEY not found"**
- Make sure you created `.streamlit/secrets.toml` with your API key
- OR set the environment variable: `export LINKUP_API_KEY="your_key"`

**"Module 'streamlit' not found"**
- Run: `pip install -r requirements.txt`
- Make sure your virtual environment is activated

**Analysis takes too long**
- This is normal! AI-powered analysis takes 1-2 minutes
- The app will show a loading spinner

---

## 🎨 What You Get

- ✅ Top 10 competitors identified
- ✅ Annual revenue (when available)
- ✅ Market share data (when available)
- ✅ Key differences vs. target company
- ✅ Source citations
- ✅ JSON export

---

**Ready to analyze competitors? Run `streamlit run streamlit_app.py` and go! 🚀**


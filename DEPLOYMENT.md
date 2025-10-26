# 🚀 Deployment Guide - Competitor Analysis Tool

This guide will help you deploy your Streamlit competitor analysis tool to the web so you can share it with anyone.

## 📋 Prerequisites

- A GitHub account (free)
- A Streamlit Cloud account (free) - sign up at [share.streamlit.io](https://share.streamlit.io)
- Your Linkup API key

---

## 🖥️ Option 1: Run Locally (Testing)

### Step 1: Set Up Your API Key

Create a secrets file:
```bash
cd /Users/gregoirelambert/Desktop/Linkup-Test
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit `.streamlit/secrets.toml` and add your API key:
```toml
LINKUP_API_KEY = "your_actual_api_key_here"
```

### Step 2: Install Dependencies

Make sure your virtual environment is activated:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Run the App

```bash
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🌐 Option 2: Deploy to Streamlit Cloud (Shareable)

This makes your app accessible to anyone via a public URL!

### Step 1: Push to GitHub

#### Initialize Git (if not already done):
```bash
cd /Users/gregoirelambert/Desktop/Linkup-Test
git init
git add .
git commit -m "Initial commit - Competitor Analysis Tool"
```

#### Create a GitHub Repository:
1. Go to [github.com](https://github.com) and create a new repository
2. Name it something like `competitor-analysis-tool`
3. Keep it **public** (required for free Streamlit hosting) or **private** (works too)
4. Don't initialize with README (you already have files)

#### Push Your Code:
```bash
git remote add origin https://github.com/Gregoire080897/competitor-analysis-tool.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Connect your GitHub account (if not already connected)
4. Select your repository: `Gregoire080897/competitor-analysis-tool`
5. Set the **Main file path**: `streamlit_app.py`
6. Click **"Deploy"**

### Step 3: Add Your API Key as a Secret

1. In Streamlit Cloud, go to your app's dashboard
2. Click on **"⚙️ Settings"** (three dots menu)
3. Click **"Secrets"**
4. Add the following:
   ```toml
   LINKUP_API_KEY = "your_actual_api_key_here"
   ```
5. Click **"Save"**

### Step 4: Share Your App! 🎉

Your app will be live at:
```
https://gregoire080897-competitor-analysis-tool-streamlit-app-xxxxx.streamlit.app
```

Share this URL with anyone - they can use it directly in their browser!

---

## 🔧 Updating Your App

When you make changes to the code:

```bash
git add .
git commit -m "Description of changes"
git push
```

Streamlit Cloud will automatically detect the changes and redeploy your app!

---

## 💡 Tips & Best Practices

### Protecting Your API Key
- ✅ **Never** commit `.streamlit/secrets.toml` to git (it's in .gitignore)
- ✅ **Always** use Streamlit Cloud secrets for production
- ✅ Monitor your Linkup API usage to avoid unexpected costs

### Performance
- Each analysis takes 1-2 minutes
- Users will consume YOUR API credits
- Consider adding a simple password protection if needed

### Adding Password Protection (Optional)

Add this to the top of `streamlit_app.py`:
```python
import streamlit as st

def check_password():
    """Returns True if the user has the correct password."""
    def password_entered():
        if st.session_state["password"] == st.secrets["APP_PASSWORD"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        return False
    elif not st.session_state["password_correct"]:
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        st.error("😕 Password incorrect")
        return False
    else:
        return True

if not check_password():
    st.stop()
```

Then add to your Streamlit secrets:
```toml
APP_PASSWORD = "your_password_here"
```

---

## 🐛 Troubleshooting

### "LINKUP_API_KEY not found"
- Check that you've added the secret in Streamlit Cloud settings
- Make sure the key name is exactly `LINKUP_API_KEY`
- Try restarting the app

### App is Slow
- This is normal - competitor analysis takes time
- Each query makes multiple API calls
- Consider using "deep" search only when needed

### "Module not found" errors
- Make sure `requirements.txt` includes all dependencies
- Streamlit Cloud will automatically install from requirements.txt

---

## 📊 Monitoring Usage

Keep an eye on your Linkup API usage at [linkup.so](https://linkup.so) dashboard.

Each analysis uses approximately:
- 2 API calls (context + main search)
- Standard depth search credits

---

## 🎨 Customization Ideas

Want to enhance your app? Try:
- Adding a sidebar with settings
- Allowing users to customize excluded domains
- Exporting results to CSV/PDF
- Adding more visualization (charts, graphs)
- Saving analysis history

---

## 📞 Need Help?

- Streamlit Docs: [docs.streamlit.io](https://docs.streamlit.io)
- Linkup Docs: [docs.linkup.so](https://docs.linkup.so)
- Community: [discuss.streamlit.io](https://discuss.streamlit.io)

---

**You're all set! 🚀** Your competitor analysis tool is now ready to share with the world!


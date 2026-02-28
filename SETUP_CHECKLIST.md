# ✅ MASTER SETUP CHECKLIST - Adaptive Education AI

## 🎯 Your Quick Setup Roadmap

Print this page or keep it handy! Check off items as you complete them.

---

## PHASE 1: Preparation (10 min)

### Prerequisites Check
- [ ] Computer has internet connection
- [ ] Browser is up to date (Chrome, Firefox, Safari)
- [ ] You have admin access to install software
- [ ] Have 500MB free disk space

### Get Your API Key
- [ ] Visit: https://platform.openai.com/api-keys
- [ ] Sign up or login to OpenAI
- [ ] Verify your email (if new account)
- [ ] Create new secret key
- [ ] Copy the key (starts with `sk_`)
- [ ] **Save it somewhere safe** ⚠️

### Find Project Folder
- [ ] Locate: `d:\AMD\adaptive-edu-ai\`
- [ ] Verify folder exists
- [ ] Can see `.env` folder inside
- [ ] Can see `start.bat` file

---

## PHASE 2: Configuration (5 min)

### Step 1: Open Configuration File
- [ ] Navigate to: `d:\AMD\adaptive-edu-ai\.env\.env`
- [ ] Right-click → Open with → Notepad
- [ ] File opens in text editor

### Step 2: Add Your API Key
- [ ] Find line: `OPENAI_API_KEY=sk_your_openai_api_key_here`
- [ ] Replace `sk_your_openai_api_key_here` with your actual key
- [ ] Example: `OPENAI_API_KEY=sk_proj_abcd1234efgh5678`
- [ ] **Do NOT include quotes**
- [ ] Verify no extra spaces

### Step 3: Save File
- [ ] Press: `Ctrl + S`
- [ ] File saves successfully
- [ ] Close the text editor

### Verify Configuration
- [ ] Reopen .env\.env file
- [ ] Confirm your key is there
- [ ] Confirm no spaces around it
- [ ] Close file

---

## PHASE 3: Dependency Installation (5 min)

### Check Python Installation
- [ ] Open Command Prompt
- [ ] Type: `python --version`
- [ ] Should show: `Python 3.9.x` or higher
- [ ] If not found, install Python from python.org

### Install Dependencies (First Time Only)
- [ ] Open Command Prompt in project folder
- [ ] Navigate to: `d:\AMD\adaptive-edu-ai\`
- [ ] Type: `pip install -r requirements_fixed.txt`
- [ ] Wait for installation (2-5 minutes)
- [ ] Should end with: `Successfully installed`
- [ ] Close Command Prompt

---

## PHASE 4: Start Application (1 min)

### Start Backend Server (Windows)
- [ ] Navigate to: `d:\AMD\adaptive-edu-ai\`
- [ ] Double-click: `start.bat`
- [ ] Command Prompt window opens
- [ ] Wait for message: `Uvicorn running on http://127.0.0.1:8000`
- [ ] **KEEP THIS WINDOW OPEN** (don't close it!)

### Alternative: Start from Command Prompt
- [ ] Open Command Prompt
- [ ] Navigate to: `d:\AMD\adaptive-edu-ai\`
- [ ] Type: `python start.bat`
- [ ] Same result

### Keep Server Running
- [ ] Backend window stays open
- [ ] You'll minimize it, not close it
- [ ] Closing it stops the server
- [ ] To stop: Press `Ctrl + C` in that window

---

## PHASE 5: Access Frontend (1 min)

### Open Web Browser
- [ ] Open: Chrome, Firefox, Safari, or Edge
- [ ] Go to address bar
- [ ] Type: `http://localhost:8000/`
- [ ] Press Enter

### Verify Frontend Loads
- [ ] Page loads (should be quick)
- [ ] See title: "Adaptive Learning AI"
- [ ] See stats boxes at top (Learning Speed, etc.)
- [ ] See chat area with welcome message
- [ ] See input box at bottom with "Send" button

### What You Should See
- [ ] Purple gradient background ✓
- [ ] White chat box ✓
- [ ] Stats display at top ✓
- [ ] Welcome message ✓
- [ ] Input field + Send button ✓

---

## PHASE 6: Test The System (2 min)

### Send First Question
- [ ] Click in input field
- [ ] Type: `How does photosynthesis work?`
- [ ] Click Send button (or press Enter)

### Watch for Response
- [ ] Input clears after sending
- [ ] Your question appears (blue, right-aligned)
- [ ] Typing indicator appears (3 dots animation)
- [ ] AI response appears (white, left-aligned)
- [ ] Response appears gradually (typing effect)

### Verify Learning Profile
- [ ] Below AI response, see blue box labeled "📊 Detected Learning Profile"
- [ ] Contains: Speed, Vocabulary, Model name, Examples, Reading time
- [ ] Shows: Learning speed detected (SLOW/MEDIUM/FAST)

### Check Stats Update
- [ ] Stats boxes update at top
- [ ] Learning Speed shows detected value
- [ ] Vocabulary Level shows value
- [ ] Questions Asked shows: 1
- [ ] Adaptation shows: ✓ Active

---

## PHASE 7: Verify Everything Works

### Success Indicators ✓
Check if you see:
- [ ] AI response (not error message)
- [ ] Response is educational (not random)
- [ ] Learning profile box shown
- [ ] Model name displayed (e.g., "GPT-4o")
- [ ] Stats updated
- [ ] No error messages

### If Something's Wrong ✗
- [ ] Check browser console (F12 → Console)
- [ ] Look for red error messages
- [ ] Note the error
- [ ] Go to PHASE 9: Troubleshooting

---

## PHASE 8: Try More Advanced Features

### Test Different Questions
- [ ] Ask beginner question: "Explain recursion in simple terms"
  - [ ] Notice: More examples, simpler language
- [ ] Ask advanced question: "Prove the Collatz conjecture"
  - [ ] Notice: Technical language, fewer examples
- [ ] Ask general question: "What is machine learning?"
  - [ ] Notice: Balanced explanation

### Verify Learning Speed Detection
- [ ] Check if learning speed changes based on question
- [ ] SLOW: When asking for simple explanations
- [ ] FAST: When asking complex questions
- [ ] MEDIUM: For general questions

### Try Different Topics
- [ ] Type: `Explain quantum mechanics`
- [ ] Type: `How do I learn Spanish?`
- [ ] Type: `What is the water cycle?`
- [ ] Verify AI responds appropriately

---

## PHASE 9: Troubleshooting

### If Backend Won't Start
- [ ] Check Python is installed: `python --version`
- [ ] Check in correct folder: `d:\AMD\adaptive-edu-ai\`
- [ ] Check dependencies: `pip install -r requirements_fixed.txt`
- [ ] Try: `python main.py` in backend folder
- [ ] Check for error messages in Command Prompt

### If Frontend Won't Load
- [ ] Backend running? (check Command Prompt window)
- [ ] Correct URL? (http://localhost:8000)
- [ ] Browser error? (check F12 → Console)
- [ ] Try different browser
- [ ] Hard refresh: Ctrl+Shift+R

### If AI Doesn't Respond
- [ ] Check browser console (F12 → Console)
- [ ] Look for error messages
- [ ] Is backend still running?
- [ ] Is API key valid? (check .env\.env)
- [ ] Run: `python verify_setup.py`

### If Getting "Rate Limited"
- [ ] Wait 1-2 minutes
- [ ] Upgrade OpenAI plan
- [ ] Check account limits at openai.com

### Quick Verification
- [ ] Run: `python verify_setup.py`
- [ ] Shows what's wrong
- [ ] Shows how to fix it

---

## PHASE 10: Optimization (Optional)

### Switch AI Models
Edit `.env\.env`:
```
PRIMARY_MODEL=gpt-4o-mini     (faster, cheaper)
PRIMARY_MODEL=claude-3-sonnet-20240229  (advanced)
```

### Adjust Settings
Edit `.env\.env`:
```
MAX_TOKENS=3000          (longer responses)
TEMPERATURE=0.5          (more focused)
PORT=8001                (different port)
```

### Performance Tuning
- [ ] Use GPT-4o-mini for testing (cheaper/faster)
- [ ] Switch to GPT-4o for production
- [ ] Monitor API usage in OpenAI dashboard

---

## PHASE 11: Maintenance

### Daily Use
- [ ] Double-click start.bat
- [ ] Wait for "Uvicorn running..."
- [ ] Open http://localhost:8000/
- [ ] Ask questions
- [ ] Close browser when done
- [ ] Stop server: Ctrl+C in Command Prompt

### Weekly Checks
- [ ] Check OpenAI usage/costs
- [ ] Verify API key still valid
- [ ] Test with all question types
- [ ] Note any issues

### Monthly Tasks
- [ ] Review API logs
- [ ] Check for updates
- [ ] Test fallback models
- [ ] Document any changes

---

## 📋 Quick Reference

### Important Paths
```
Project: d:\AMD\adaptive-edu-ai\
Config:  d:\AMD\adaptive-edu-ai\.env\.env
API:     http://localhost:8000
Docs:    http://localhost:8000/docs
```

### Key Files
```
start.bat ..................... Start server
verify_setup.py ............... Verify setup
QUICK_START_SETUP.md .......... 5-min guide
SETUP_COMPLETE.md ............ Full guide
```

### Commands
```
python verify_setup.py ........ Check setup
python start.bat .............. Start (alt)
pip install -r requirements_fixed.txt ... Install deps
```

---

## 🆘 Emergency Bypass

If stuck, run this to fix most issues:

### Windows Command Prompt
```
cd d:\AMD\adaptive-edu-ai
python verify_setup.py
python -m pip install -r requirements_fixed.txt
python start.bat
```

Then open: http://localhost:8000/

---

## ✅ Final Checklist

Before declaring success, verify:
- [ ] API key obtained from OpenAI
- [ ] API key added to .env\.env
- [ ] Dependencies installed
- [ ] Backend server running (Command Prompt shows "Uvicorn running")
- [ ] Frontend loads (http://localhost:8000/)
- [ ] Can ask question
- [ ] Receive AI response
- [ ] Learning profile displays
- [ ] Model name shown
- [ ] No errors in console

**If all checked: YOU'RE DONE! 🎉**

---

## 📞 Help Resources

| Issue | Solution | Time |
|-------|----------|------|
| Need quick start | QUICK_START_SETUP.md | 5 min |
| Full instructions | SETUP_COMPLETE.md | 30 min |
| Want diagrams | VISUAL_GUIDE.md | 10 min |
| Technical details | IMPLEMENTATION_SUMMARY.md | 15 min |
| Verify setup | python verify_setup.py | 1 min |

---

## 🎓 Getting Started Questions

**Q: How long should setup take?**
A: 10-15 minutes total

**Q: Is it free?**
A: First 5$ of credits from OpenAI, then pay-as-you-go

**Q: Can I switch models?**
A: Yes! Edit .env\.env PRIMARY_MODEL=

**Q: Is my data private?**
A: Yes, no data stored. Stateless system.

**Q: What if something breaks?**
A: Run `python verify_setup.py` and follow suggestions

---

## 🚀 Next Level

After completing basic setup:

1. **Day 1**: Get familiar with interface
2. **Day 2**: Try different question types
3. **Day 3**: Read SETUP_COMPLETE.md
4. **Day 4**: Explore advanced options
5. **Day 5**: Consider production deployment

---

## 📝 Notes

Write down anything important:

```
API Key obtained: _____________________
Date completed: _____________________
Model used: _____________________
Server running on: _____________________
Notes: _____________________
```

---

## 🎉 YOU'RE READY!

Just follow this checklist step by step.

If you get stuck on ANY item, run:
```
python verify_setup.py
```

It will tell you exactly what's wrong!

---

**Good luck! Happy learning! 📚✨🚀**

Remember: Each step only takes 1-2 minutes!

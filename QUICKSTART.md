# ELIZA - Quick Start Guide

## 🚀 Quick Start (3 Steps)

### 1. Install Dependencies

```bash
pip install flask
```

Or if needed:
```bash
pip install flask --break-system-packages
```

### 2. Choose Your Mode

#### A) Interactive Chat (Simplest)
```bash
python eliza.py
```
Then select Option 1

#### B) Web Interface (Best for Demos)
```bash
python eliza_web.py
```
Open browser to: http://localhost:5000

#### C) Run Tests (Show All Features)
```bash
python eliza_test.py
```

## 📝 What Each File Does

- **eliza.py** - Main ELIZA chatbot (40+ patterns, reflection mechanism)
- **eliza_web.py** - Web server with visualization
- **eliza_test.py** - Comprehensive testing suite (8 test categories)
- **templates/index.html** - Web UI with pattern analysis
- **README.md** - Full documentation

## 🎯 For Your Presentation

### Demo Flow:

1. **Start:** Open web interface
   ```bash
   python eliza_web.py
   ```

2. **Show ELIZA Effect:**
   - Type: "I am feeling depressed"
   - Watch pattern matching visualization
   - Show how reflection creates illusion

3. **Break the Illusion:**
   - Type: "What did I just say?"
   - Type: "The sky is green"
   - Expose limitations

4. **Run Tests:**
   ```bash
   python eliza_test.py
   ```
   - Shows all 8 test categories
   - Generates comprehensive report

## 🎓 Key Points for Presentation

1. **Pattern Matching** - Sequential rule search
2. **First Match Principle** - Takes first matching pattern
3. **Reflection** - Mirrors user's words (I → you, my → your)
4. **Stateless** - No memory between messages
5. **ELIZA Effect** - Illusion of understanding

## ⚡ One-Line Demo

```bash
python eliza.py
```
Choose option 4 (runs everything)

## 📊 Test Results

After running tests, you'll get:
- Pattern matching validation
- Vulnerability demonstrations
- ELIZA effect examples
- Comprehensive report
- Optional JSON export

## 🐛 Troubleshooting

**Issue:** Flask not found
**Fix:** `pip install flask`

**Issue:** Port 5000 in use
**Fix:** Edit `eliza_web.py`, change port to 5001

**Issue:** Templates not found
**Fix:** Make sure `templates/` folder is in same directory

## ✅ Deliverables Checklist

For your course submission:

- [x] Presentation (already done)
- [x] Technical Implementation (eliza.py)
- [x] Web Demo (eliza_web.py + templates)
- [x] Test Suite (eliza_test.py)
- [x] Documentation (README.md)
- [x] Quick Start Guide (this file)

## 💡 Pro Tips

1. **For live demos:** Use web interface (shows visualization)
2. **For reports:** Run test suite (generates comprehensive data)
3. **For understanding:** Read code comments in eliza.py
4. **For presentations:** Run option 4 (shows everything)

---

**Total Lines of Code:** ~1000+  
**Patterns Implemented:** 40+  
**Test Categories:** 8  
**Demo Modes:** 3  

**Time to Run:** < 5 minutes for everything

Good luck with your presentation! 🎉

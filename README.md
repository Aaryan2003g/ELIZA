# ELIZA - Mechanics of the Mirror: Under the Hood

**Course:** Conversational AI  
**Author:** Aaryan Gurav  
**Project:** Technical Implementation of ELIZA Chatbot

---

## 📋 Project Overview

This project provides a complete Python implementation of ELIZA, the 1966 chatbot created by Joseph Weizenbaum at MIT. ELIZA simulates a Rogerian psychotherapist using simple pattern matching and demonstrates the fundamental illusion in conversational AI: **fluency ≠ understanding**.

## 🎯 Learning Objectives

This implementation demonstrates:

1. **Keyword Detection** - How ELIZA identifies specific patterns in user input
2. **Variable Extraction** - Capturing and storing parts of user sentences
3. **Reflection Mechanism** - Mirroring user language to create empathy illusion
4. **Template Responses** - Pre-defined response selection and filling
5. **The ELIZA Effect** - How users perceive understanding in simple pattern matching
6. **Fundamental Limitations** - Exposing lack of memory, reasoning, and semantic understanding

## 📁 Project Structure

```
eliza-project/
├── eliza.py                 # Core ELIZA implementation
├── eliza_test.py           # Comprehensive test suite
├── eliza_web.py            # Flask web interface
├── templates/
│   └── index.html          # Web UI with visualization
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project files**

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

For systems requiring `--break-system-packages`:

```bash
pip install flask --break-system-packages
```

## 💻 Usage

### Option 1: Interactive Command Line

Run the main ELIZA program:

```bash
python eliza.py
```

**Available Options:**
- Option 1: Interactive ELIZA Session (chat with ELIZA)
- Option 2: Demonstrate ELIZA Effect (see example patterns)
- Option 3: Demonstrate Vulnerabilities (expose limitations)
- Option 4: Run All Demonstrations

### Option 2: Web Interface (Recommended for Presentations)

Start the web server:

```bash
python eliza_web.py
```

Then open your browser to: `http://localhost:5000`

**Features:**
- Real-time chat interface
- Pattern matching visualization
- Live analysis of keyword detection
- Response template display

### Option 3: Comprehensive Testing

Run the full test suite:

```bash
python eliza_test.py
```

This runs 8 comprehensive tests demonstrating:
- Keyword Detection
- Variable Extraction
- Reflection Mechanism
- Template Responses
- Vulnerabilities
- ELIZA Effect
- Statelessness
- Deterministic Behavior

## 🔍 How ELIZA Works

### The Mirror Mechanism: Pattern → Reflection

```
1. USER INPUT: "I am feeling sad"
   ↓
2. KEYWORD DETECTION: Match pattern "I am (.*)"
   ↓
3. VARIABLE EXTRACTION: Capture "feeling sad"
   ↓
4. REFLECTION: Transform "I" → "you", "am" → "are"
   Result: "you are feeling sad"
   ↓
5. TEMPLATE SELECTION: Choose from response templates
   - "How long have you been {0}?"
   - "How do you feel about being {0}?"
   ↓
6. OUTPUT: "How long have you been feeling sad?"
```

## 🎭 The ELIZA Effect

The **ELIZA Effect** refers to the human tendency to:

1. **Anthropomorphize** - Attribute human qualities to machines
2. **Project Meaning** - Fill in gaps with our own interpretation
3. **Perceive Empathy** - See reflection as understanding
4. **Over-trust** - Believe the system comprehends more than it does

### Example:

**User:** "My mother never understood me"  
**ELIZA:** "Tell me more about your mother."

**User Perception:** "ELIZA understands family dynamics!"  
**Reality:** Simple keyword match on "mother" + generic template

## 📊 Key Patterns Implemented

ELIZA includes 40+ pattern-response rules organized by priority.

## 🎓 Educational Value

### Key Lesson:

> **Fluency ≠ Understanding**

Modern LLMs can amplify the ELIZA effect, making it even harder to distinguish surface-level coherence from genuine comprehension.

## 🎬 Demo Instructions

### For Live Presentation:

1. **Start with Web Interface:**
   ```bash
   python eliza_web.py
   ```

2. **Run Test Suite:**
   ```bash
   python eliza_test.py
   ```

3. **Interactive Session:**
   ```bash
   python eliza.py
   ```

---

**Built for understanding the foundations of Conversational AI**

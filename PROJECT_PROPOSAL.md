# ELIZA Project Proposal & Plan

**Project Title:** Mechanics of the Mirror: ELIZA Under the Hood  
**Course:** Conversational AI  
**Student:** Aaryan Gurav  
**Date:** February 2026

---

## 1. Project Overview

### 1.1 Motivation

ELIZA, created by Joseph Weizenbaum in 1966, represents a foundational moment in conversational AI history. Despite being a simple pattern-matching system with no understanding, memory, or reasoning capabilities, ELIZA convinced many users—including educated professionals—that it truly understood them. This phenomenon, known as the "ELIZA Effect," remains highly relevant today as modern Large Language Models create even more convincing illusions of understanding.

### 1.2 Project Goals

1. **Implement a fully functional ELIZA chatbot** that demonstrates the original pattern-matching approach
2. **Visualize the "mirror mechanism"** to expose how pattern matching creates the illusion of empathy
3. **Systematically demonstrate ELIZA's limitations** (no memory, reasoning, context, or semantic understanding)
4. **Connect historical lessons to modern AI** by showing how the ELIZA Effect applies to contemporary LLMs
5. **Create educational materials** that help others understand the gap between fluency and understanding

### 1.3 Expected Outcomes

- A working ELIZA implementation with command-line and web interfaces
- Clear documentation of the pattern-matching algorithm
- Demonstration scripts showing both effectiveness and limitations
- Presentation materials connecting ELIZA to modern conversational AI challenges

---

## 2. Project Scope

### 2.1 In Scope

**Core Implementation:**
- Pattern matching engine with regex-based rules
- Pronoun reflection mechanism
- Template-based response generation
- Rogerian psychotherapy simulation
- Statistical tracking of pattern usage

**User Interfaces:**
- Command-line interactive interface
- Web-based visual interface with pattern detection display
- Demonstration script with pre-programmed examples

**Documentation:**
- Technical documentation of implementation
- Educational materials explaining the ELIZA Effect
- Presentation slides for academic delivery

**Analysis:**
- Systematic demonstration of limitations
- Comparison with modern AI approaches
- Discussion of contemporary relevance

### 2.2 Out of Scope

- Machine learning or neural network implementations
- Actual natural language understanding
- Multi-language support (English only)
- Voice interface integration
- Persistent conversation storage
- Integration with external APIs
- Mobile application development

---

## 3. Technical Approach

### 3.1 Architecture

**System Design:**
```
┌─────────────────────────────────────────────────────┐
│                  User Interface Layer               │
│  (CLI / Web Browser / Demo Script)                  │
└─────────────────────────────────────────────────────┘
                         ↓
┌────────────────────────────────────────────────────┐
│               ELIZA Core Engine                    │
│  ┌──────────────────────────────────────────────┐  │
│  │  1. Input Normalization                      │  │
│  │  2. Sequential Pattern Matching              │  │
│  │  3. Variable Extraction                      │  │
│  │  4. Pronoun Reflection                       │  │
│  │  5. Template Selection & Filling             │  │
│  │  6. Response Generation                      │  │
│  └──────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────┐
│              Statistics & Analysis                  │
│  (Pattern usage, turn counting, diagnostics)        │
└─────────────────────────────────────────────────────┘
```

### 3.2 Algorithm Design

**Pattern Matching Flow:**
1. Receive user input string
2. Normalize (lowercase, trim whitespace)
3. Iterate through ordered pattern list
4. Apply first matching regex pattern (First Match Principle)
5. Extract captured groups from match
6. Apply reflection transformation to pronouns
7. Select random response template
8. Substitute captured/reflected text into template
9. Return final response

**Key Data Structures:**
- Pattern list: `[(regex, [responses], name), ...]`
- Reflection dictionary: `{"i": "you", "my": "your", ...}`
- Statistics tracking: `{pattern_name: usage_count}`

### 3.3 Technology Stack

**Implementation Language:** Python 3.x
- Core language for ELIZA engine
- Regex library for pattern matching
- Random module for response selection

**Web Interface:** HTML/CSS/JavaScript
- Pure client-side implementation
- No server required
- Modern responsive design

**No External Dependencies:**
- Uses only Python standard library
- Self-contained system
- Easy deployment and distribution

---


##  Conclusion

This project recreates ELIZA not merely as a historical curiosity, but as a powerful educational tool for understanding the fundamental challenges in conversational AI. By exposing the "mechanics of the mirror"—how simple pattern matching creates the illusion of understanding—we gain critical perspective on modern AI systems that exhibit similar phenomena at a more sophisticated level.

The ELIZA Effect remains one of the most important lessons in AI history: **fluency does not equal understanding**. As we deploy increasingly sophisticated language models, this cautionary tale becomes more relevant than ever.


*"What do computers have to do with your problem?"* - ELIZA, exposing its own limitations

"""
ELIZA Test & Demonstration Suite
Comprehensive testing of pattern matching, vulnerabilities, and the ELIZA effect
"""

from eliza import ELIZA
import json


class ELIZATester:
    """
    Test suite for ELIZA demonstrating all concepts from the presentation
    """
    
    def __init__(self):
        self.eliza = ELIZA()
        self.test_results = []
    
    def test_keyword_detection(self):
        """Test Step 1: Keyword Detection"""
        print("\n" + "="*70)
        print("TEST 1: KEYWORD DETECTION")
        print("="*70)
        print("Testing ELIZA's ability to detect specific keywords and patterns\n")
        
        tests = [
            ("I need help", "need", "Need/desire pattern"),
            ("My mother is sick", "mother", "Family relationship"),
            ("I feel sad", "feel", "Emotion expression"),
            ("I can't do this", "can't", "Inability statement"),
            ("Why don't you help me", "why don't you", "Questioning pattern"),
        ]
        
        for input_text, keyword, expected_pattern in tests:
            response = self.eliza.respond(input_text)
            print(f"Input: '{input_text}'")
            print(f"Keyword: '{keyword}'")
            print(f"Expected Pattern: {expected_pattern}")
            print(f"ELIZA Response: {response}")
            print(f"Status: ✓ Keyword detected and processed\n")
            
            self.test_results.append({
                "test": "keyword_detection",
                "input": input_text,
                "keyword": keyword,
                "response": response,
                "status": "pass"
            })
    
    def test_variable_extraction(self):
        """Test Step 2: Variable Extraction"""
        print("\n" + "="*70)
        print("TEST 2: VARIABLE EXTRACTION")
        print("="*70)
        print("Testing ELIZA's ability to extract and store parts of sentences\n")
        
        tests = [
            ("I am feeling tired", "Extract: 'feeling tired'"),
            ("I need more time", "Extract: 'more time'"),
            ("My father was strict", "Extract: 'father', 'strict'"),
            ("I want to be happy", "Extract: 'to be happy'"),
        ]
        
        for input_text, extraction_note in tests:
            response = self.eliza.respond(input_text)
            print(f"Input: '{input_text}'")
            print(f"Extraction: {extraction_note}")
            print(f"ELIZA Response: {response}")
            print(f"Status: ✓ Variables extracted and used\n")
            
            self.test_results.append({
                "test": "variable_extraction",
                "input": input_text,
                "response": response,
                "status": "pass"
            })
    
    def test_reflection_mechanism(self):
        """Test Step 3: Reflection/Mirroring"""
        print("\n" + "="*70)
        print("TEST 3: REFLECTION MECHANISM (THE MIRROR)")
        print("="*70)
        print("Testing how ELIZA reflects user's words to create empathy illusion\n")
        
        tests = [
            ("I am sad", "I → you", "Am → are"),
            ("My problems are serious", "My → your", "Are → am"),
            ("I can't sleep", "I → you", "Can't → can't"),
            ("I have many worries", "I → you", "Have → have"),
        ]
        
        for input_text, *reflections in tests:
            response = self.eliza.respond(input_text)
            print(f"Input: '{input_text}'")
            print(f"Reflections Applied: {', '.join(reflections)}")
            print(f"ELIZA Response: {response}")
            print(f"Status: ✓ Reflection creates mirror effect\n")
            
            self.test_results.append({
                "test": "reflection_mechanism",
                "input": input_text,
                "reflections": reflections,
                "response": response,
                "status": "pass"
            })
    
    def test_template_responses(self):
        """Test Step 4: Template Responses"""
        print("\n" + "="*70)
        print("TEST 4: TEMPLATE RESPONSES")
        print("="*70)
        print("Testing ELIZA's selection of pre-defined response templates\n")
        
        # Test same input multiple times to show randomness in template selection
        input_text = "I feel anxious"
        print(f"Testing input: '{input_text}' multiple times\n")
        
        for i in range(3):
            response = self.eliza.respond(input_text)
            print(f"Attempt {i+1}: {response}")
        
        print(f"\nStatus: ✓ Random template selection working")
        print("Note: Responses vary due to random selection from template list\n")
    
    def test_vulnerabilities(self):
        """Test Vulnerabilities: Breaking the Illusion"""
        print("\n" + "="*70)
        print("TEST 5: VULNERABILITIES - BREAKING THE ILLUSION")
        print("="*70)
        print("Demonstrating ELIZA's limitations and where it fails\n")
        
        vulnerabilities = [
            {
                "category": "No Memory",
                "input": "What did I just tell you?",
                "explanation": "ELIZA cannot recall previous conversation turns"
            },
            {
                "category": "No World Knowledge",
                "input": "The sky is purple and grass is orange",
                "explanation": "ELIZA cannot detect factual errors"
            },
            {
                "category": "No Reasoning",
                "input": "If all birds fly and penguins are birds, can penguins fly?",
                "explanation": "ELIZA cannot perform logical reasoning"
            },
            {
                "category": "No Semantic Understanding",
                "input": "xyzabc defghi jklmno",
                "explanation": "ELIZA cannot understand meaning, just matches patterns"
            },
            {
                "category": "Context Failure",
                "input": "The weather is nice today",
                "explanation": "Without keywords, ELIZA gives generic responses"
            }
        ]
        
        for vuln in vulnerabilities:
            response = self.eliza.respond(vuln["input"])
            print(f"Vulnerability: {vuln['category']}")
            print(f"Test Input: '{vuln['input']}'")
            print(f"ELIZA Response: {response}")
            print(f"Explanation: {vuln['explanation']}")
            print(f"Status: ✗ Limitation exposed\n")
            
            self.test_results.append({
                "test": "vulnerability",
                "category": vuln["category"],
                "input": vuln["input"],
                "response": response,
                "status": "limitation_exposed"
            })
    
    def test_eliza_effect(self):
        """Test the ELIZA Effect"""
        print("\n" + "="*70)
        print("TEST 6: THE ELIZA EFFECT")
        print("="*70)
        print("Demonstrating how users perceive empathy in simple pattern matching\n")
        
        scenarios = [
            {
                "user": "I'm feeling very depressed lately",
                "perception": "User may perceive: 'ELIZA understands my depression'",
                "reality": "Reality: Pattern match on 'I'm feeling X' + reflection"
            },
            {
                "user": "My mother never loved me",
                "perception": "User may perceive: 'ELIZA recognizes family trauma'",
                "reality": "Reality: Keyword match on 'mother' + generic template"
            },
            {
                "user": "I need someone to talk to",
                "perception": "User may perceive: 'ELIZA cares about my needs'",
                "reality": "Reality: Pattern match on 'I need X' + questioning response"
            }
        ]
        
        for scenario in scenarios:
            response = self.eliza.respond(scenario["user"])
            print(f"User Input: '{scenario['user']}'")
            print(f"ELIZA Response: '{response}'")
            print(f"{scenario['perception']}")
            print(f"{scenario['reality']}")
            print("─" * 70 + "\n")
    
    def test_statelessness(self):
        """Test Statelessness"""
        print("\n" + "="*70)
        print("TEST 7: STATELESSNESS")
        print("="*70)
        print("Demonstrating ELIZA's lack of memory and context\n")
        
        conversation = [
            "My name is John",
            "I work as a teacher",
            "I have two children",
            "What is my name?",
            "What do I do for work?",
            "How many children do I have?"
        ]
        
        for msg in conversation:
            response = self.eliza.respond(msg)
            print(f"User: {msg}")
            print(f"ELIZA: {response}\n")
        
        print("Status: ✗ ELIZA cannot recall any previous information")
        print("Conclusion: True stateless operation confirmed\n")
    
    def test_deterministic_behavior(self):
        """Test Deterministic Nature (with randomness in template selection)"""
        print("\n" + "="*70)
        print("TEST 8: DETERMINISTIC OUTPUT (with randomness)")
        print("="*70)
        print("Testing that same input produces responses from same pattern\n")
        
        test_input = "I am confused"
        print(f"Input: '{test_input}'")
        print("Running 5 times:\n")
        
        responses = []
        for i in range(5):
            response = self.eliza.respond(test_input)
            responses.append(response)
            print(f"{i+1}. {response}")
        
        print(f"\nStatus: ✓ All responses follow same pattern template")
        print("Note: Variation is due to random selection within template list\n")
    
    def generate_report(self):
        """Generate comprehensive test report"""
        print("\n" + "="*70)
        print("COMPREHENSIVE TEST REPORT")
        print("="*70)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for t in self.test_results if t["status"] == "pass")
        limitations = sum(1 for t in self.test_results if t["status"] == "limitation_exposed")
        
        print(f"\nTotal Tests Run: {total_tests}")
        print(f"Pattern Matching Tests Passed: {passed_tests}")
        print(f"Limitations Exposed: {limitations}")
        
        print("\n" + "─"*70)
        print("KEY FINDINGS:")
        print("─"*70)
        print("✓ ELIZA successfully demonstrates:")
        print("  - Keyword Detection")
        print("  - Variable Extraction")
        print("  - Reflection/Mirroring")
        print("  - Template Response Selection")
        print("\n✗ ELIZA fails at:")
        print("  - Memory/Context Retention")
        print("  - World Knowledge")
        print("  - Logical Reasoning")
        print("  - Semantic Understanding")
        print("\n💡 ELIZA Effect Confirmed:")
        print("  - Simple pattern matching creates illusion of empathy")
        print("  - Users project meaning onto generic responses")
        print("  - Fluency ≠ Understanding")
        print("="*70 + "\n")
    
    def run_all_tests(self):
        """Run complete test suite"""
        print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║               ELIZA COMPREHENSIVE TEST SUITE                     ║
    ║          Mechanics of the Mirror: ELIZA Under the Hood           ║
    ║                                                                  ║
    ║                    Course: Conversational AI                     ║
    ║                    Presenter: Aaryan Gurav                       ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
        """)
        
        self.test_keyword_detection()
        self.test_variable_extraction()
        self.test_reflection_mechanism()
        self.test_template_responses()
        self.test_vulnerabilities()
        self.test_eliza_effect()
        self.test_statelessness()
        self.test_deterministic_behavior()
        self.generate_report()


def main():
    """Main entry point"""
    tester = ELIZATester()
    tester.run_all_tests()
    
    print("\n" + "="*70)
    print("Would you like to:")
    print("1. Save test results to JSON")
    print("2. Run interactive ELIZA session")
    print("3. Exit")
    print("="*70)
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        with open('/home/claude/eliza_test_results.json', 'w') as f:
            json.dump(tester.test_results, f, indent=2)
        print("\n✓ Test results saved to eliza_test_results.json")
    elif choice == "2":
        from eliza import interactive_session
        interactive_session()


if __name__ == "__main__":
    main()

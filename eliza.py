"""
ELIZA - A Pattern Matching Chatbot
Mechanics of the Mirror: ELIZA Under the Hood
Author: Aaryan Gurav
Course: Conversational AI

This implementation demonstrates:
1. Keyword Detection
2. Variable Extraction
3. Template Responses
4. Rephrased Output (Mirror Mechanism)
"""

import re
import random


class ELIZA:
    """
    ELIZA chatbot implementation demonstrating rule-based pattern matching.
    
    Key Characteristics:
    - Stateless: No memory of previous conversations
    - Symbolic: Pattern matching without semantic understanding
    - Deterministic: Predictable responses based on rules
    - No Learning: Cannot adapt or improve over time
    """
    
    def __init__(self):
        # Initialize conversation state (minimal, demonstrating statelessness)
        self.previous_input = None
        
        # Reflection transformations (for mirroring user input)
        self.reflections = {
            "am": "are",
            "was": "were",
            "i": "you",
            "i'd": "you would",
            "i've": "you have",
            "i'll": "you will",
            "my": "your",
            "are": "am",
            "you've": "I have",
            "you'll": "I will",
            "your": "my",
            "yours": "mine",
            "you": "me",
            "me": "you",
            "myself": "yourself",
            "yourself": "myself"
        }
        
        # Pattern-Response Rules (ordered by priority)
        # Each pattern has: (pattern, list_of_responses)
        self.patterns = [
            # High priority patterns - specific emotional keywords
            (r'i need (.*)',
             ["Why do you need {0}?",
              "Would it really help you to get {0}?",
              "Are you sure you need {0}?"]),
            
            (r'why don\'?t you (.*)',
             ["Do you really think I don't {0}?",
              "Perhaps eventually I will {0}.",
              "Do you really want me to {0}?"]),
            
            (r'why can\'?t i (.*)',
             ["Do you think you should be able to {0}?",
              "If you could {0}, what would you do?",
              "I don't know -- why can't you {0}?",
              "Have you really tried?"]),
            
            (r'i can\'?t (.*)',
             ["How do you know you can't {0}?",
              "Perhaps you could {0} if you tried.",
              "What would it take for you to {0}?"]),
            
            (r'i am (.*)',
             ["Did you come to me because you are {0}?",
              "How long have you been {0}?",
              "How do you feel about being {0}?"]),
            
            (r'i\'?m (.*)',
             ["How does being {0} make you feel?",
              "Do you enjoy being {0}?",
              "Why do you tell me you're {0}?",
              "Why do you think you're {0}?"]),
            
            (r'are you (.*)',
             ["Why does it matter whether I am {0}?",
              "Would you prefer it if I were not {0}?",
              "Perhaps you believe I am {0}.",
              "I may be {0} -- what do you think?"]),
            
            (r'what (.*)',
             ["Why do you ask?",
              "How would an answer to that help you?",
              "What do you think?"]),
            
            (r'how (.*)',
             ["How do you suppose?",
              "Perhaps you can answer your own question.",
              "What is it you're really asking?"]),
            
            (r'because (.*)',
             ["Is that the real reason?",
              "What other reasons come to mind?",
              "Does that reason apply to anything else?",
              "If {0}, what else must be true?"]),
            
            (r'(.*) sorry (.*)',
             ["There are many times when no apology is needed.",
              "What feelings do you have when you apologize?"]),
            
            (r'hello(.*)',
             ["Hello... I'm glad you could drop by today.",
              "Hi there... how are you today?",
              "Hello, how are you feeling today?"]),
            
            (r'i think (.*)',
             ["Do you doubt {0}?",
              "Do you really think so?",
              "But you're not sure {0}?"]),
            
            (r'(.*) friend (.*)',
             ["Tell me more about your friends.",
              "When you think of a friend, what comes to mind?",
              "Why don't you tell me about a childhood friend?"]),
            
            (r'yes',
             ["You seem quite sure.",
              "OK, but can you elaborate a bit?"]),
            
            (r'(.*) computer(.*)',
             ["Are you really talking about me?",
              "Does it seem strange to talk to a computer?",
              "How do computers make you feel?",
              "Do computers worry you?"]),
            
            (r'is it (.*)',
             ["Do you think it is {0}?",
              "Perhaps it's {0} -- what do you think?",
              "If it were {0}, what would you do?",
              "It could well be that {0}."]),
            
            (r'it is (.*)',
             ["You seem very certain.",
              "If I told you that it probably isn't {0}, what would you feel?"]),
            
            (r'can you (.*)',
             ["What makes you think I can't {0}?",
              "If I could {0}, then what?",
              "Why do you ask if I can {0}?"]),
            
            (r'can i (.*)',
             ["Perhaps you don't want to {0}.",
              "Do you want to be able to {0}?",
              "If you could {0}, would you?"]),
            
            (r'you are (.*)',
             ["Why do you think I am {0}?",
              "Does it please you to think that I'm {0}?",
              "Perhaps you would like me to be {0}.",
              "Perhaps you're really talking about yourself?"]),
            
            (r'you\'?re (.*)',
             ["Why do you say I am {0}?",
              "Why do you think I am {0}?",
              "Are we talking about you, or me?"]),
            
            (r'i don\'?t (.*)',
             ["Don't you really {0}?",
              "Why don't you {0}?",
              "Do you want to {0}?"]),
            
            (r'i feel (.*)',
             ["Good, tell me more about these feelings.",
              "Do you often feel {0}?",
              "When do you usually feel {0}?",
              "When you feel {0}, what do you do?"]),
            
            (r'i have (.*)',
             ["Why do you tell me that you've {0}?",
              "Have you really {0}?",
              "Now that you have {0}, what will you do next?"]),
            
            (r'i would (.*)',
             ["Could you explain why you would {0}?",
              "Why would you {0}?",
              "Who else knows that you would {0}?"]),
            
            (r'is there (.*)',
             ["Do you think there is {0}?",
              "It's likely that there is {0}.",
              "Would you like there to be {0}?"]),
            
            (r'my (.*)',
             ["I see, your {0}.",
              "Why do you say that your {0}?",
              "When your {0}, how do you feel?"]),
            
            (r'you (.*)',
             ["We should be discussing you, not me.",
              "Why do you say that about me?",
              "Why do you care whether I {0}?"]),
            
            (r'why (.*)',
             ["Why don't you tell me the reason why {0}?",
              "Why do you think {0}?"]),
            
            (r'i want (.*)',
             ["What would it mean to you if you got {0}?",
              "Why do you want {0}?",
              "What would you do if you got {0}?",
              "If you got {0}, then what would you do?"]),
            
            (r'(.*) mother(.*)',
             ["Tell me more about your mother.",
              "What was your relationship with your mother like?",
              "How do you feel about your mother?",
              "How does this relate to your feelings today?",
              "Good family relations are important."]),
            
            (r'(.*) father(.*)',
             ["Tell me more about your father.",
              "How did your father make you feel?",
              "How do you feel about your father?",
              "Does your relationship with your father relate to your feelings today?",
              "Do you have trouble showing affection with your family?"]),
            
            (r'(.*) child(.*)',
             ["Did you have close friends as a child?",
              "What is your favorite childhood memory?",
              "Do you remember any dreams or nightmares from childhood?",
              "Did the other children sometimes tease you?",
              "How do you think your childhood experiences relate to your feelings today?"]),
            
            (r'(.*)\?',
             ["Why do you ask that?",
              "Please consider whether you can answer your own question.",
              "Perhaps the answer lies within yourself?",
              "Why don't you tell me?"]),
            
            # Low priority - generic fallback responses
            (r'quit',
             ["Thank you for talking with me.",
              "Good-bye.",
              "Thank you, that will be $150. Have a good day!"]),
            
            (r'(.*)',
             ["Please tell me more.",
              "Let's change focus a bit... Tell me about your family.",
              "Can you elaborate on that?",
              "Why do you say that {0}?",
              "I see.",
              "Very interesting.",
              "{0}.",
              "I see. And what does that tell you?",
              "How does that make you feel?",
              "How do you feel when you say that?"])
        ]
    
    def reflect(self, fragment):
        """
        Apply reflection transformations to mirror user's language.
        This creates the illusion of understanding by rephrasing user input.
        
        Example: "I am sad" -> "you are sad"
        """
        tokens = fragment.lower().split()
        reflected_tokens = []
        
        for token in tokens:
            if token in self.reflections:
                reflected_tokens.append(self.reflections[token])
            else:
                reflected_tokens.append(token)
        
        return ' '.join(reflected_tokens)
    
    def analyze(self, statement):
        """
        Core pattern matching algorithm.
        
        Process:
        1. Sequential Rule Search - iterate through patterns in order
        2. First Match Principle - execute first matching pattern
        3. Variable Extraction - capture parts of user input
        4. Template Response - select response and fill with variables
        
        This demonstrates ELIZA's deterministic, stateless nature.
        """
        # Store for demonstration of statelessness
        self.previous_input = statement
        
        # Iterate through patterns (Sequential Rule Search)
        for pattern, responses in self.patterns:
            match = re.match(pattern, statement.rstrip(".!"))
            
            if match:
                # First Match Principle - use first matching pattern
                response = random.choice(responses)
                
                # Variable Extraction and Reflection
                if match.groups():
                    # Extract captured groups
                    captured = match.group(1)
                    # Apply reflection transformations
                    reflected = self.reflect(captured)
                    # Fill template with reflected text
                    return response.format(reflected)
                else:
                    return response
        
        # Should never reach here due to catch-all pattern
        return "Please tell me more."
    
    def respond(self, statement):
        """
        Generate response to user input.
        This is the main interface method.
        """
        return self.analyze(statement.lower())


def demonstrate_eliza_effect():
    """
    Demonstrate the ELIZA effect with example conversations.
    Shows how simple pattern matching creates illusion of understanding.
    """
    print("=" * 70)
    print("DEMONSTRATING THE ELIZA EFFECT")
    print("=" * 70)
    print("\nExample conversations showing pattern matching in action:\n")
    
    eliza = ELIZA()
    
    examples = [
        ("I am feeling sad today", "Emotional keyword detection"),
        ("My mother never understood me", "Family relationship pattern"),
        ("I need help with my problems", "Need/desire pattern"),
        ("Why can't I be happy?", "Question pattern with reflection"),
        ("You are just a computer", "Deflection to user"),
    ]
    
    for user_input, explanation in examples:
        response = eliza.respond(user_input)
        print(f"User: {user_input}")
        print(f"ELIZA: {response}")
        print(f"[Pattern: {explanation}]")
        print()


def interactive_session():
    """
    Run an interactive ELIZA session.
    """
    eliza = ELIZA()
    
    print("=" * 70)
    print("ELIZA - Rogerian Psychotherapy Simulation")
    print("=" * 70)
    print("\nHello. I am ELIZA. I will be your psychotherapist today.")
    print("Tell me about your problems. (Type 'quit' to exit)\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'quit':
                print(f"\nELIZA: {eliza.respond('quit')}")
                break
            
            response = eliza.respond(user_input)
            print(f"ELIZA: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nELIZA: Goodbye.")
            break
        except EOFError:
            print("\n\nELIZA: Goodbye.")
            break


def demonstrate_vulnerabilities():
    """
    Demonstrate ELIZA's vulnerabilities and limitations.
    Shows how the illusion breaks down.
    """
    print("\n" + "=" * 70)
    print("DEMONSTRATING ELIZA'S VULNERABILITIES")
    print("=" * 70)
    print("\nExamples that expose ELIZA's limitations:\n")
    
    eliza = ELIZA()
    
    vulnerabilities = [
        ("What did I just say?", "Memory-based question - ELIZA has no memory"),
        ("The sky is green and grass is blue", "Factual incorrectness - no world knowledge"),
        ("If all cats are animals and Fluffy is a cat, what is Fluffy?", "Logical reasoning - incapable"),
        ("asdfghjkl", "Ambiguous input - no clear pattern"),
        ("I went to the store", "Context without keywords - generic response"),
    ]
    
    for user_input, vulnerability in vulnerabilities:
        response = eliza.respond(user_input)
        print(f"User: {user_input}")
        print(f"ELIZA: {response}")
        print(f"[Vulnerability: {vulnerability}]")
        print()


if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║          MECHANICS OF THE MIRROR: ELIZA UNDER THE HOOD           ║
    ║                                                                  ║
    ║          Course: Conversational AI                               ║
    ║          Presenter: Aaryan Gurav                                 ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    print("\nChoose an option:")
    print("1. Interactive ELIZA Session")
    print("2. Demonstrate ELIZA Effect (Examples)")
    print("3. Demonstrate Vulnerabilities")
    print("4. Run All Demonstrations")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        interactive_session()
    elif choice == "2":
        demonstrate_eliza_effect()
    elif choice == "3":
        demonstrate_vulnerabilities()
    elif choice == "4":
        demonstrate_eliza_effect()
        demonstrate_vulnerabilities()
        print("\nWould you like to try an interactive session? (y/n): ", end="")
        if input().strip().lower() == 'y':
            interactive_session()
    else:
        print("Invalid choice. Running interactive session...")
        interactive_session()

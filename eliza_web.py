"""
ELIZA Web Interface
Interactive demonstration with real-time pattern visualization
"""

from flask import Flask, render_template, request, jsonify
from eliza import ELIZA
import re

app = Flask(__name__)
eliza_bot = ELIZA()

def analyze_pattern_match(user_input):
    """
    Analyze which pattern matched and extract debugging information
    """
    statement = user_input.lower().rstrip(".!")
    
    for i, (pattern, responses) in enumerate(eliza_bot.patterns):
        match = re.match(pattern, statement)
        if match:
            return {
                'pattern_index': i,
                'pattern': pattern,
                'matched': True,
                'captured_groups': match.groups() if match.groups() else [],
                'response_options': responses
            }
    
    return {
        'pattern_index': -1,
        'pattern': 'No match',
        'matched': False,
        'captured_groups': [],
        'response_options': []
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get response
    bot_response = eliza_bot.respond(user_message)
    
    # Get pattern analysis
    pattern_info = analyze_pattern_match(user_message)
    
    return jsonify({
        'response': bot_response,
        'pattern_info': pattern_info
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)

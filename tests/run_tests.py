import csv
import sys
import os

# Add the root directory to path so we can import src modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.chatbot import get_answer

def run_tests():
    print("Starting Chatbot Tests...\n")
    passed = 0
    failed = 0

    with open('tests/sample_questions.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            question = row.get('Question', '').strip()
            expected_answer = row.get('Expected Answer', '').strip()
            category = row.get('Category', '').strip()

            if not question:
                continue

            print(f"Testing: {question}")
            
            # Call your backend function!
            actual_answer = get_answer(question)
            
            # Simple check: did the bot say something?
            if actual_answer and len(actual_answer) > 5:
                print(f"   [PASS] Bot replied: {actual_answer[:50]}...\n")
                passed += 1
            else:
                print(f"   [FAIL] Bot failed to reply properly.\n")
                failed += 1

    print(f"Test Results: {passed} Passed, {failed} Failed.")

if __name__ == "__main__":
    run_tests()
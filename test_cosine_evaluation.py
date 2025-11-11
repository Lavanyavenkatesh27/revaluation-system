"""
Test script to verify cosine similarity evaluation functionality
This script tests the cosine similarity evaluator directly without needing the full server
"""

import sys
import os

# Add python_backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python_backend'))

from utils.config import Config
from services.cosine_evaluator import CosineEvaluator
from services.text_preprocessor import TextPreprocessor

def test_cosine_similarity():
    """Test cosine similarity evaluation with sample data"""
    
    print("=" * 80)
    print("Testing Cosine Similarity Evaluation")
    print("=" * 80)
    
    # Initialize config and evaluator
    config = Config()
    evaluator = CosineEvaluator(config)
    preprocessor = TextPreprocessor()
    
    # Initialize evaluator
    print("\n1. Initializing Cosine Evaluator...")
    if evaluator.initialize():
        print("   ✓ Cosine Evaluator initialized successfully")
    else:
        print("   ✗ Failed to initialize Cosine Evaluator")
        return False
    
    # Sample student answer
    student_answer = """
    Google App Engine is a cloud platform provided by Google. 
    It follows the Platform as a Service (PaaS) model. 
    It provides load balancing capabilities and automatic scaling.
    """
    
    # Sample questions with key phrases
    questions = [
        {
            'number': 1,
            'text': 'What is Google App Engine?',
            'max_marks': 5,
            'key_phrases': [
                {
                    'phrase': 'platform provided by Google',
                    'marks': 2,
                    'synonyms': ['cloud platform by Google', 'Google cloud platform'],
                    'required': True
                },
                {
                    'phrase': 'PaaS model',
                    'marks': 2,
                    'synonyms': ['platform as a service', 'PaaS'],
                    'required': True
                },
                {
                    'phrase': 'load balancing',
                    'marks': 1,
                    'synonyms': ['load balancer', 'traffic distribution'],
                    'required': False
                }
            ]
        },
        {
            'number': 2,
            'text': 'Explain the main features of cloud computing.',
            'max_marks': 3,
            'key_phrases': [
                {
                    'phrase': 'scalability',
                    'marks': 1,
                    'synonyms': ['automatic scaling', 'scaling'],
                    'required': False
                },
                {
                    'phrase': 'on-demand resources',
                    'marks': 1,
                    'synonyms': ['on demand', 'elastic resources'],
                    'required': False
                },
                {
                    'phrase': 'pay-as-you-go',
                    'marks': 1,
                    'synonyms': ['pay per use', 'usage-based pricing'],
                    'required': False
                }
            ]
        }
    ]
    
    # Preprocess student answer
    print("\n2. Preprocessing student answer...")
    preprocessed_text = preprocessor.preprocess(student_answer)
    print(f"   Original length: {len(student_answer)} characters")
    print(f"   Preprocessed length: {len(preprocessed_text)} characters")
    print(f"   Preprocessed text: {preprocessed_text[:100]}...")
    
    # Evaluate using cosine similarity
    print("\n3. Evaluating student answer using cosine similarity...")
    evaluation_result = evaluator.evaluate(preprocessed_text, questions)
    
    if not evaluation_result.get('success'):
        print(f"   ✗ Evaluation failed: {evaluation_result.get('error')}")
        return False
    
    # Display results
    print("\n4. Evaluation Results:")
    print("-" * 80)
    print(f"Total Score: {evaluation_result.get('total_score', 0)} / {evaluation_result.get('max_score', 0)}")
    print(f"Overall Percentage: {evaluation_result.get('overall_percentage', 0)}%")
    print(f"Evaluation Method: {evaluation_result.get('evaluation_method', 'N/A')}")
    
    print("\n5. Question-wise Results:")
    print("-" * 80)
    
    for question_result in evaluation_result.get('questions', []):
        print(f"\nQuestion {question_result.get('question_number', 'N/A')}: {question_result.get('question', '')[:60]}...")
        print(f"  Score: {question_result.get('total_score', 0)} / {question_result.get('max_score', 0)}")
        print(f"  Percentage: {question_result.get('percentage', 0)}%")
        
        print("\n  Matched Key Phrases:")
        for phrase in question_result.get('matched_phrases', []):
            status = "✓" if phrase.get('matched', False) else "✗"
            print(f"    {status} {phrase.get('key_phrase', '')}")
            print(f"       Similarity: {phrase.get('similarity', 0):.4f}")
            print(f"       Marks Awarded: {phrase.get('marks_awarded', 0)} / {phrase.get('max_marks', 0)}")
            if phrase.get('required', False):
                print(f"       [REQUIRED PHRASE]")
    
    print("\n" + "=" * 80)
    print("Test Summary:")
    print("=" * 80)
    
    # Test individual similarity scores
    print("\n6. Testing Individual Similarity Scores:")
    print("-" * 80)
    
    test_cases = [
        ("Google App Engine is a cloud platform by Google", "platform provided by Google", "High similarity expected"),
        ("It uses PaaS model", "PaaS model", "Exact match expected"),
        ("It provides load balancing", "load balancing", "Exact match expected"),
        ("This is completely unrelated text", "platform provided by Google", "Low similarity expected"),
    ]
    
    for student_text, key_phrase, description in test_cases:
        result = evaluator.evaluate_overall(student_text, key_phrase)
        if result.get('success'):
            similarity = result.get('similarity', 0)
            print(f"  Student: '{student_text[:40]}...'")
            print(f"  Key Phrase: '{key_phrase}'")
            print(f"  Similarity: {similarity:.4f} ({similarity*100:.2f}%)")
            print(f"  Expected: {description}")
            print()
    
    print("=" * 80)
    print("Cosine Similarity Evaluation Test Completed!")
    print("=" * 80)
    
    return True

if __name__ == '__main__':
    try:
        success = test_cosine_similarity()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


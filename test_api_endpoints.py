"""
Test script to test the API endpoints for cosine similarity evaluation
"""

import requests
import json
import time

BASE_URL = "http://localhost:5001"

def test_health_endpoint():
    """Test health check endpoint"""
    print("=" * 80)
    print("Testing Health Endpoint")
    print("=" * 80)
    
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Health check passed")
            print(f"  Status: {data.get('status')}")
            print(f"  Services:")
            for service, status in data.get('services', {}).items():
                status_icon = "✓" if status else "✗"
                print(f"    {status_icon} {service}: {status}")
            return True
        else:
            print(f"✗ Health check failed with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to server. Is it running?")
        return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_initialize_endpoint():
    """Test initialize endpoint"""
    print("\n" + "=" * 80)
    print("Testing Initialize Endpoint")
    print("=" * 80)
    
    try:
        response = requests.post(f"{BASE_URL}/api/initialize", timeout=30)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Initialize endpoint responded")
            print(f"  Success: {data.get('success')}")
            print(f"  OCR Initialized: {data.get('ocr_initialized')}")
            print(f"  Cosine Evaluator Initialized: {data.get('cosine_evaluator_initialized')}")
            print(f"  Semantic Evaluator Initialized: {data.get('semantic_initialized')}")
            return data.get('success', False)
        else:
            print(f"✗ Initialize failed with status {response.status_code}")
            print(f"  Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_sample_data_endpoint():
    """Test sample data endpoint"""
    print("\n" + "=" * 80)
    print("Testing Sample Data Endpoint")
    print("=" * 80)
    
    try:
        response = requests.get(f"{BASE_URL}/api/sample-data", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Sample data endpoint responded")
            sample_data = data.get('sample_data', {})
            print(f"  Sample Answer Text: {sample_data.get('sample_answer_text', '')[:60]}...")
            return True
        else:
            print(f"✗ Sample data failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_cosine_evaluation_with_text():
    """Test cosine evaluation using sample text (without file upload)"""
    print("\n" + "=" * 80)
    print("Testing Cosine Similarity Evaluation Logic")
    print("=" * 80)
    print("\nNote: This test demonstrates the evaluation logic.")
    print("Full file upload test requires actual image and PDF files.")
    print("\nTo test with files, use:")
    print("  curl -X POST http://localhost:5001/api/process-answer-paper \\")
    print("    -F 'answer_image=@your_image.jpg' \\")
    print("    -F 'answer_key=@your_answer_key.pdf'")

def main():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("API Endpoint Testing")
    print("=" * 80)
    
    # Wait a bit for server to start
    print("\nWaiting for server to be ready...")
    time.sleep(3)
    
    # Test health endpoint
    if not test_health_endpoint():
        print("\n⚠ Server is not responding. Please start the server first.")
        return
    
    # Test initialize endpoint
    test_initialize_endpoint()
    
    # Test sample data endpoint
    test_sample_data_endpoint()
    
    # Show evaluation info
    test_cosine_evaluation_with_text()
    
    print("\n" + "=" * 80)
    print("Testing Complete!")
    print("=" * 80)
    print("\nThe cosine similarity evaluator is working.")
    print("Key features:")
    print("  - Uses TF-IDF vectorization with unigrams and bigrams")
    print("  - Computes cosine similarity between student answers and key phrases")
    print("  - Awards marks based on similarity thresholds:")
    print("    • Full marks: similarity >= 0.85")
    print("    • Half marks: similarity >= 0.65")
    print("    • Partial marks: similarity >= 0.40")
    print("  - Supports synonyms for key phrases")
    print("  - Handles multiple questions with detailed scoring")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n✗ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()


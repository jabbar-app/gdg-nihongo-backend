#!/usr/bin/env python3
"""
Simple test script to verify the backend is working correctly.
Run this after starting the backend server.
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8080"


def test_health_check():
    """Test the health check endpoint."""
    print("Testing health check endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        response.raise_for_status()
        data = response.json()
        if data.get("status") == "healthy":
            print("✓ Health check passed")
            return True
        else:
            print(f"✗ Health check failed: {data}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Health check failed: {e}")
        return False


def test_analyze_endpoint():
    """Test the analyze endpoint with a sample sentence."""
    print("\nTesting analyze endpoint...")
    test_sentence = "仕事を始めます"
    
    try:
        response = requests.post(
            f"{BASE_URL}/analyze",
            json={"sentence": test_sentence},
            timeout=30
        )
        response.raise_for_status()
        data = response.json()
        
        # Check required fields
        required_fields = ["translation", "words", "grammar", "kanji", "politeness"]
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            print(f"✗ Analyze endpoint failed: Missing fields {missing_fields}")
            return False
        
        print(f"✓ Analyze endpoint passed")
        print(f"\nResponse preview:")
        print(f"  Translation: {data.get('translation', 'N/A')}")
        print(f"  Words: {len(data.get('words', []))} items")
        print(f"  Kanji: {len(data.get('kanji', []))} items")
        print(f"  Politeness: {data.get('politeness', 'N/A')}")
        print(f"\nFull response:")
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Analyze endpoint failed: {e}")
        if hasattr(e.response, 'text'):
            print(f"  Error details: {e.response.text}")
        return False


def test_error_handling():
    """Test error handling with invalid input."""
    print("\nTesting error handling...")
    
    # Test empty sentence
    try:
        response = requests.post(
            f"{BASE_URL}/analyze",
            json={"sentence": ""},
            timeout=5
        )
        if response.status_code == 400:
            print("✓ Empty sentence validation works")
        else:
            print(f"✗ Empty sentence validation failed: Expected 400, got {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Error handling test failed: {e}")
        return False
    
    # Test missing sentence field
    try:
        response = requests.post(
            f"{BASE_URL}/analyze",
            json={},
            timeout=5
        )
        if response.status_code in [400, 422]:
            print("✓ Missing field validation works")
            return True
        else:
            print(f"✗ Missing field validation failed: Expected 400/422, got {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Error handling test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 50)
    print("Nihongo Breakdown Backend Test Suite")
    print("=" * 50)
    
    # Check if server is running
    if not test_health_check():
        print("\n✗ Server is not running or not accessible.")
        print("  Make sure the backend is running on http://localhost:8080")
        sys.exit(1)
    
    # Run tests
    results = []
    results.append(("Health Check", test_health_check()))
    results.append(("Analyze Endpoint", test_analyze_endpoint()))
    results.append(("Error Handling", test_error_handling()))
    
    # Summary
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result[1] for result in results)
    if all_passed:
        print("\n✓ All tests passed!")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()


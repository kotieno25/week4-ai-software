"""
Task 1: AI-Powered Code Completion
Write a Python function to sort a list of dictionaries by a specific key.
Compare AI-suggested code with manual implementation.
"""

import time
import random
from typing import List, Dict, Any

# ============================================================================
# MANUAL IMPLEMENTATION (Written by developer)
# ============================================================================

def manual_sort_dict_list(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Manually implemented function to sort a list of dictionaries by a specific key.
    
    Args:
        data: List of dictionaries to sort
        key: Key to sort by
        reverse: If True, sort in descending order
        
    Returns:
        Sorted list of dictionaries
    """
    if not data or not key:
        return data
    
    # Check if key exists in all dictionaries
    for item in data:
        if key not in item:
            raise KeyError(f"Key '{key}' not found in dictionary")
    
    # Manual sorting using bubble sort (inefficient but demonstrates manual approach)
    sorted_data = data.copy()
    n = len(sorted_data)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if reverse:
                if sorted_data[j][key] < sorted_data[j + 1][key]:
                    sorted_data[j], sorted_data[j + 1] = sorted_data[j + 1], sorted_data[j]
            else:
                if sorted_data[j][key] > sorted_data[j + 1][key]:
                    sorted_data[j], sorted_data[j + 1] = sorted_data[j + 1], sorted_data[j]
    
    return sorted_data

# ============================================================================
# AI-SUGGESTED IMPLEMENTATION (Simulating GitHub Copilot suggestions)
# ============================================================================

def ai_sort_dict_list(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    AI-suggested function to sort a list of dictionaries by a specific key.
    This simulates what GitHub Copilot might suggest.
    
    Args:
        data: List of dictionaries to sort
        key: Key to sort by
        reverse: If True, sort in descending order
        
    Returns:
        Sorted list of dictionaries
    """
    return sorted(data, key=lambda x: x[key], reverse=reverse)

# ============================================================================
# PERFORMANCE COMPARISON AND ANALYSIS
# ============================================================================

def generate_test_data(size: int = 1000) -> List[Dict[str, Any]]:
    """Generate test data for performance comparison."""
    data = []
    for i in range(size):
        data.append({
            'id': i,
            'name': f'Item_{i}',
            'value': random.randint(1, 1000),
            'score': random.uniform(0, 100)
        })
    return data

def performance_comparison():
    """Compare performance between manual and AI-suggested implementations."""
    print("=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)
    
    test_sizes = [100, 500, 1000, 2000]
    
    for size in test_sizes:
        print(f"\nTest with {size} items:")
        test_data = generate_test_data(size)
        
        # Test manual implementation
        start_time = time.time()
        try:
            manual_result = manual_sort_dict_list(test_data, 'value')
            manual_time = time.time() - start_time
            print(f"Manual implementation: {manual_time:.6f} seconds")
        except Exception as e:
            print(f"Manual implementation failed: {e}")
            manual_time = float('inf')
        
        # Test AI-suggested implementation
        start_time = time.time()
        try:
            ai_result = ai_sort_dict_list(test_data, 'value')
            ai_time = time.time() - start_time
            print(f"AI-suggested implementation: {ai_time:.6f} seconds")
        except Exception as e:
            print(f"AI-suggested implementation failed: {e}")
            ai_time = float('inf')
        
        # Calculate efficiency ratio
        if manual_time != float('inf') and ai_time != float('inf'):
            ratio = manual_time / ai_time
            print(f"AI implementation is {ratio:.2f}x {'faster' if ratio > 1 else 'slower'}")
        
        # Verify results are equivalent
        if manual_time != float('inf') and ai_time != float('inf'):
            if manual_result == ai_result:
                print("Results are equivalent")
            else:
                print("Results differ!")

def functionality_test():
    """Test both implementations with various scenarios."""
    print("\n" + "=" * 60)
    print("FUNCTIONALITY TEST")
    print("=" * 60)
    
    # Test data
    test_cases = [
        {
            'name': 'Basic sorting',
            'data': [
                {'name': 'Alice', 'age': 30},
                {'name': 'Bob', 'age': 25},
                {'name': 'Charlie', 'age': 35}
            ],
            'key': 'age',
            'expected': [
                {'name': 'Bob', 'age': 25},
                {'name': 'Alice', 'age': 30},
                {'name': 'Charlie', 'age': 35}
            ]
        },
        {
            'name': 'Reverse sorting',
            'data': [
                {'id': 1, 'value': 10},
                {'id': 2, 'value': 5},
                {'id': 3, 'value': 15}
            ],
            'key': 'value',
            'reverse': True,
            'expected': [
                {'id': 3, 'value': 15},
                {'id': 1, 'value': 10},
                {'id': 2, 'value': 5}
            ]
        },
        {
            'name': 'Empty list',
            'data': [],
            'key': 'any_key',
            'expected': []
        }
    ]
    
    for test_case in test_cases:
        print(f"\nTesting: {test_case['name']}")
        
        # Test manual implementation
        try:
            manual_result = manual_sort_dict_list(
                test_case['data'], 
                test_case['key'], 
                test_case.get('reverse', False)
            )
            manual_success = manual_result == test_case['expected']
            print(f"Manual: {'PASS' if manual_success else 'FAIL'}")
        except Exception as e:
            print(f"Manual: ERROR - {e}")
        
        # Test AI implementation
        try:
            ai_result = ai_sort_dict_list(
                test_case['data'], 
                test_case['key'], 
                test_case.get('reverse', False)
            )
            ai_success = ai_result == test_case['expected']
            print(f"AI: {'PASS' if ai_success else 'FAIL'}")
        except Exception as e:
            print(f"AI: ERROR - {e}")

def code_quality_analysis():
    """Analyze code quality aspects of both implementations."""
    print("\n" + "=" * 60)
    print("CODE QUALITY ANALYSIS")
    print("=" * 60)
    
    print("\nMANUAL IMPLEMENTATION:")
    print("+ Detailed error handling")
    print("+ Comprehensive documentation")
    print("+ Type hints included")
    print("+ Defensive programming (key validation)")
    print("- Inefficient algorithm (O(n²) bubble sort)")
    print("- More verbose and complex")
    print("- Harder to maintain")
    
    print("\nAI-SUGGESTED IMPLEMENTATION:")
    print("+ Concise and readable")
    print("+ Uses built-in optimized sort (O(n log n))")
    print("+ Leverages Python's lambda functions")
    print("+ Less code to maintain")
    print("+ Industry standard approach")
    print("- Minimal error handling")
    print("- Less documentation")
    print("- No validation of key existence")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("AI-Powered Code Completion Analysis")
    print("Comparing Manual vs AI-Suggested Implementations")
    
    functionality_test()
    performance_comparison()
    code_quality_analysis()
    
    print("\n" + "=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)
    print("""
The AI-suggested implementation is significantly more efficient and follows
Python best practices. While the manual implementation shows good defensive
programming, the AI approach leverages built-in optimizations and is more
maintainable. For production code, the AI-suggested version is preferable,
though it could benefit from additional error handling.

Key Takeaways:
1. AI tools excel at suggesting idiomatic, efficient code
2. Built-in functions are often optimized better than custom implementations
3. Balance between efficiency and defensive programming is important
4. AI suggestions can significantly reduce development time while maintaining quality
""")

"""
Test script to verify Network Traffic Analyzer installation
Run this to check if all dependencies are properly installed
"""

import sys

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing module imports...")
    
    tests = [
        ("Flask", "flask"),
        ("Flask-CORS", "flask_cors"),
        ("Scapy", "scapy.all"),
    ]
    
    all_passed = True
    
    for name, module in tests:
        try:
            __import__(module)
            print(f"✓ {name} installed correctly")
        except ImportError as e:
            print(f"✗ {name} NOT installed: {e}")
            all_passed = False
    
    return all_passed


def test_packet_analyzer():
    """Test if packet analyzer module loads"""
    print("\nTesting packet analyzer module...")
    
    try:
        sys.path.insert(0, 'src')
        from packet_analyzer import PacketAnalyzer, get_analyzer
        print("✓ packet_analyzer.py loads correctly")
        
        # Test instantiation
        analyzer = PacketAnalyzer()
        print("✓ PacketAnalyzer instantiates correctly")
        
        # Test methods exist
        methods = ['start_capture', 'stop_capture', 'get_statistics', 
                   'get_recent_packets', 'reset_statistics']
        for method in methods:
            if hasattr(analyzer, method):
                print(f"✓ Method '{method}' exists")
            else:
                print(f"✗ Method '{method}' missing")
                return False
        
        return True
    except Exception as e:
        print(f"✗ Error loading packet analyzer: {e}")
        return False


def test_web_files():
    """Test if web interface files exist"""
    print("\nTesting web interface files...")
    
    import os
    
    files = [
        "templates/index.html",
        "static/css/style.css",
        "static/js/app.js"
    ]
    
    all_exist = True
    
    for filepath in files:
        if os.path.exists(filepath):
            print(f"✓ {filepath} exists")
        else:
            print(f"✗ {filepath} missing")
            all_exist = False
    
    return all_exist


def main():
    """Run all tests"""
    print("=" * 60)
    print("Network Traffic Analyzer - Installation Test")
    print("=" * 60)
    print()
    
    results = []
    
    # Run tests
    results.append(("Module Imports", test_imports()))
    results.append(("Packet Analyzer", test_packet_analyzer()))
    results.append(("Web Interface Files", test_web_files()))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary:")
    print("=" * 60)
    
    all_passed = True
    for test_name, passed in results:
        status = "PASS" if passed else "FAIL"
        symbol = "✓" if passed else "✗"
        print(f"{symbol} {test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n✓ All tests passed! You're ready to run the application.")
        print("\nTo start the application, run:")
        print("  sudo python app.py  (Linux/Mac)")
        print("  python app.py       (Windows as Administrator)")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        print("\nTo install dependencies, run:")
        print("  pip install -r requirements.txt")
    
    print()
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

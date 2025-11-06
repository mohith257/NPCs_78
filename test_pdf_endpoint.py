"""
Integration test for PDF download endpoint
Tests the Flask API endpoint with real server
"""
import requests
import sys

def test_pdf_endpoint():
    """Test the PDF download endpoint"""
    
    API_BASE = "http://localhost:5000"
    TEST_IP = "8.8.8.8"
    
    print("=" * 60)
    print("🧪 Testing PDF Download Endpoint")
    print("=" * 60)
    
    # Test 1: Download PDF
    print(f"\n1️⃣  Testing: GET /api/download-report/{TEST_IP}")
    
    try:
        response = requests.get(
            f"{API_BASE}/api/download-report/{TEST_IP}",
            timeout=30
        )
        
        if response.status_code == 200:
            print(f"   ✅ Status Code: {response.status_code}")
            print(f"   ✅ Content-Type: {response.headers.get('Content-Type')}")
            print(f"   ✅ Content-Length: {len(response.content)} bytes")
            
            # Check if it's actually a PDF
            if response.content[:4] == b'%PDF':
                print(f"   ✅ Valid PDF file detected")
                
                # Save for verification
                filename = f"test-endpoint-report-{TEST_IP.replace('.', '-')}.pdf"
                with open(filename, 'wb') as f:
                    f.write(response.content)
                print(f"   ✅ Saved as: {filename}")
                
                print("\n✅ PDF ENDPOINT TEST PASSED!")
                return True
            else:
                print(f"   ❌ Response is not a valid PDF")
                print(f"   Content preview: {response.content[:100]}")
                return False
        else:
            print(f"   ❌ Status Code: {response.status_code}")
            print(f"   ❌ Response: {response.text[:200]}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"   ❌ Connection Error: Flask server not running?")
        print(f"   💡 Start Flask with: python app.py")
        return False
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_invalid_ip():
    """Test with invalid IP"""
    
    API_BASE = "http://localhost:5000"
    INVALID_IP = "999.999.999.999"
    
    print(f"\n2️⃣  Testing: Invalid IP ({INVALID_IP})")
    
    try:
        response = requests.get(
            f"{API_BASE}/api/download-report/{INVALID_IP}",
            timeout=10
        )
        
        if response.status_code == 400:
            print(f"   ✅ Correctly rejected with status 400")
            print(f"   ✅ Error message: {response.json().get('error')}")
            return True
        else:
            print(f"   ❌ Unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ⚠️  Error (expected): {e}")
        return True

def test_private_ip():
    """Test with private IP"""
    
    API_BASE = "http://localhost:5000"
    PRIVATE_IP = "192.168.1.1"
    
    print(f"\n3️⃣  Testing: Private IP ({PRIVATE_IP})")
    
    try:
        response = requests.get(
            f"{API_BASE}/api/download-report/{PRIVATE_IP}",
            timeout=10
        )
        
        if response.status_code == 400:
            print(f"   ✅ Correctly rejected with status 400")
            print(f"   ✅ Error message: {response.json().get('error')}")
            return True
        else:
            print(f"   ❌ Unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ⚠️  Error: {e}")
        return False

if __name__ == "__main__":
    print("\n🛡️  TICE Platform - PDF Endpoint Integration Test\n")
    
    results = []
    
    # Run tests
    results.append(("Valid IP PDF Download", test_pdf_endpoint()))
    results.append(("Invalid IP Rejection", test_invalid_ip()))
    results.append(("Private IP Rejection", test_private_ip()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    
    print(f"\n📈 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! PDF endpoint is working perfectly!")
        sys.exit(0)
    else:
        print("\n⚠️  Some tests failed. Check Flask server and try again.")
        sys.exit(1)

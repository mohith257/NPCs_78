"""
Quick test of dark web intelligence with known Tor exit nodes
"""
from api.darkweb_intel import DarkWebIntelligence
import json

print("🧪 Testing Dark Web Intelligence Detection\n")
print("=" * 70)

# Initialize the dark web intelligence module
dw = DarkWebIntelligence()

# Test IPs
test_cases = [
    ("171.25.193.25", "Tor Exit Node #1"),
    ("80.67.167.81", "Tor Exit Node #2"),
    ("8.8.8.8", "Google DNS (Clean)"),
    ("185.220.101.1", "Mock APT41 IP"),
]

for ip, description in test_cases:
    print(f"\n📍 Testing: {ip} ({description})")
    print("-" * 70)
    
    try:
        result = dw.check_ip(ip)
        
        print(f"   Found in Dark Web: {result['found_in_darkweb']}")
        print(f"   Tor Exit Node: {result['tor_exit_node']}")
        print(f"   Threat Level: {result['threat_level']}")
        print(f"   Indicators: {len(result['indicators'])}")
        
        if result['indicators']:
            print(f"   └─ {', '.join(result['indicators'])}")
        
        if result['malware_urls']['found']:
            print(f"   Malware URLs: {result['malware_urls']['url_count']} found")
        
        # Show JSON for first result
        if ip == test_cases[0][0]:
            print("\n   📄 Full JSON Response:")
            print("   " + "-" * 66)
            print("   " + json.dumps(result, indent=6).replace("\n", "\n   "))
        
    except Exception as e:
        print(f"   ❌ Error: {e}")

print("\n" + "=" * 70)
print("✅ Dark Web Intelligence Test Complete!")
print("=" * 70)
print("\n💡 Now test in the frontend:")
print("   1. Go to http://localhost:8080")
print("   2. Enter IP: 171.25.193.25")
print("   3. Click 'Analyze IP Address'")
print("   4. Look for the 🕵️ Dark Web Intelligence card")
print("   5. Should show 'ACTIVITY DETECTED' with Tor warning\n")

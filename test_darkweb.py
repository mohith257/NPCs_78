"""
Quick test script for dark web intelligence integration
"""
import json
from api.darkweb_intel import DarkWebIntelligence

# Initialize dark web intelligence
darkweb = DarkWebIntelligence()

# Test with a known Tor exit node
print("Testing Dark Web Intelligence...")
print("=" * 50)

test_ips = [
    "185.220.101.1",  # Known Tor exit node
    "8.8.8.8",        # Clean IP (Google DNS)
]

for ip in test_ips:
    print(f"\n🔍 Testing IP: {ip}")
    print("-" * 50)
    
    try:
        result = darkweb.check_ip(ip)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"❌ Error: {e}")

print("\n✅ Dark Web Intelligence test complete!")

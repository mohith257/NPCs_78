"""
Test MITRE Scraper Directly
Tests the MITRE ATT&CK web scraper with known APT groups
"""
import sys
sys.path.insert(0, 'd:\\TICE hackthaon project')

from mitre.scraper import MITREAttackScraper
import json

def test_mitre_scraper():
    """Test MITRE scraper with known APT groups"""
    
    print("=" * 80)
    print("TESTING MITRE ATT&CK WEB SCRAPER")
    print("=" * 80)
    print()
    
    scraper = MITREAttackScraper()
    
    # Test with known APT groups
    test_groups = ['APT28', 'APT29', 'Lazarus', 'APT1']
    
    for group_name in test_groups:
        print(f"\nTesting group: {group_name}")
        print("-" * 80)
        
        profile = scraper.get_group_profile(group_name)
        
        if profile['found']:
            print(f"✓ Found: {profile['group_name']}")
            print(f"  MITRE ID: {profile['group_id']}")
            print(f"  Attribution: {profile['attribution']}")
            print(f"  Aliases: {', '.join(profile['aliases']) if profile['aliases'] else 'None'}")
            print(f"  Description: {profile['description'][:200]}...")
            print(f"  Techniques: {len(profile['techniques'])}")
            print(f"  Software: {len(profile['software'])}")
            
            # Show first few techniques
            if profile['techniques']:
                print(f"\n  Sample Techniques:")
                for tech in profile['techniques'][:3]:
                    print(f"    - {tech['id']}: {tech['name']}")
            
            # Show first few software
            if profile['software']:
                print(f"\n  Sample Software:")
                for sw in profile['software'][:3]:
                    print(f"    - {sw}")
        else:
            print(f"✗ Not found: {group_name}")
        
        print()
    
    print("=" * 80)
    print("MITRE SCRAPER TEST COMPLETE")
    print("=" * 80)

if __name__ == '__main__':
    test_mitre_scraper()

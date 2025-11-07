"""
Test Mock Threat Database Integration
Test that mock IPs are properly detected and enriched with MITRE intelligence
"""

import sys
import json
from config import config
from core.correlator import ThreatCorrelator

def test_mock_ips():
    """Test analysis of mock threat IPs"""
    
    # Initialize correlator
    correlator = ThreatCorrelator(config)
    
    # Test IPs from mock database
    test_ips = [
        "1.222.92.35",  # APT41 (China)
        "1.225.51.122",  # Lazarus Group (North Korea)
        "1.235.192.131",  # APT36 (Pakistan)
        "2.55.122.202",  # APT29 (Russia)
    ]
    
    print("=" * 80)
    print("MOCK THREAT DATABASE TEST")
    print("=" * 80)
    print()
    
    for ip in test_ips:
        print(f"\n{'='*80}")
        print(f"Testing IP: {ip}")
        print(f"{'='*80}")
        
        try:
            # Analyze IP
            profile = correlator.analyze_ip(ip, use_cache=False)
            
            # Display results
            print(f"\n✅ Analysis Complete!")
            print(f"   IP Address: {profile.ip_address}")
            print(f"   Threat Score: {profile.threat_score}/100")
            print(f"   Risk Level: {profile.risk_level.upper()}")
            print(f"   Is Malicious: {profile.is_malicious}")
            
            # Display threat actor info
            if profile.threat_actor:
                print(f"\n🎯 THREAT ACTOR DETECTED:")
                print(f"   Actor: {profile.threat_actor}")
                print(f"   Type: {profile.threat_type}")
                if profile.campaign:
                    print(f"   Campaign: {profile.campaign}")
            
            # Display MITRE intelligence
            mitre = profile.mitre_intelligence
            if mitre.get('found'):
                print(f"\n🛡️ MITRE ATT&CK INTELLIGENCE:")
                
                # APT Groups
                apt_groups = mitre.get('apt_groups', [])
                if apt_groups:
                    print(f"   APT Groups: {', '.join(apt_groups)}")
                
                # Country
                country = mitre.get('country')
                if country:
                    print(f"   Attribution: {country}")
                
                # Tactics
                tactics = mitre.get('tactics', [])
                if tactics:
                    print(f"   Tactics: {', '.join(tactics[:5])}")
                
                # Techniques
                techniques = mitre.get('techniques', [])
                if techniques:
                    print(f"   Techniques: {len(techniques)} identified")
                    for tech in techniques[:3]:
                        print(f"      - {tech.get('id')}: {tech.get('name')}")
                
                # Target Sectors
                target_sectors = mitre.get('target_sectors', [])
                if target_sectors:
                    print(f"   Target Sectors: {', '.join(target_sectors)}")
                
                # Target Regions
                target_regions = mitre.get('target_regions', [])
                if target_regions:
                    print(f"   Target Regions: {', '.join(target_regions)}")
            
            # Display malware families
            if profile.malware_families:
                print(f"\n🦠 MALWARE FAMILIES:")
                print(f"   {', '.join(profile.malware_families)}")
            
            # Display threat categories
            if profile.categories:
                print(f"\n📋 THREAT CATEGORIES:")
                print(f"   {', '.join(profile.categories)}")
            
            print(f"\n{'='*80}")
            
        except Exception as e:
            print(f"❌ Error analyzing {ip}: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*80)
    print("TEST COMPLETE")
    print("="*80)


if __name__ == "__main__":
    test_mock_ips()

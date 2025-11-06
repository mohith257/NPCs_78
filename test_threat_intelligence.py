"""
Test MITRE ATT&CK Threat Intelligence Integration
Tests the complete threat intelligence pipeline
"""
import sys
sys.path.insert(0, 'd:\\TICE hackthaon project')

from mitre.intelligence_correlator import ThreatIntelligenceCorrelator
import json

def test_threat_intelligence():
    """Test threat intelligence with known APT IP"""
    
    print("=" * 80)
    print("TESTING MITRE ATT&CK THREAT INTELLIGENCE INTEGRATION")
    print("=" * 80)
    print()
    
    # Initialize correlator
    correlator = ThreatIntelligenceCorrelator()
    
    # Test with a potentially malicious IP
    # Note: Using a generic IP for testing - in production, use known APT IPs
    test_ip = "8.8.8.8"  # Using Google DNS as safe test
    
    print(f"Analyzing IP: {test_ip}")
    print("-" * 80)
    
    # Run analysis
    result = correlator.analyze_ip(test_ip)
    
    # Display results
    print(f"\nFound: {result['found']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Threat Actors: {len(result['threat_actors'])}")
    print(f"Malware Families: {len(result['malware_families'])}")
    print(f"Campaigns: {len(result['campaigns'])}")
    print(f"Techniques: {len(result['techniques'])}")
    
    print(f"\nOTX Pulse Count: {result['otx_pulse_count']}")
    print(f"ThreatFox IOC Count: {result['threatfox_ioc_count']}")
    print(f"MITRE Group Count: {result['mitre_group_count']}")
    
    print(f"\nIs C2 Server: {result['is_c2_server']}")
    print(f"Is Botnet: {result['is_botnet']}")
    print(f"Has APT Attribution: {result['has_apt_attribution']}")
    
    # Show threat actors
    if result['threat_actors']:
        print("\n" + "=" * 80)
        print("THREAT ACTORS IDENTIFIED:")
        print("=" * 80)
        for actor in result['threat_actors']:
            print(f"\nName: {actor['name']}")
            print(f"MITRE ID: {actor['mitre_id']}")
            print(f"Attribution: {actor['attribution']}")
            print(f"Aliases: {', '.join(actor['aliases']) if actor['aliases'] else 'None'}")
            print(f"Description: {actor['description'][:200]}...")
    
    # Show malware
    if result['malware_families']:
        print("\n" + "=" * 80)
        print("MALWARE FAMILIES:")
        print("=" * 80)
        print(', '.join(result['malware_families'][:10]))
    
    # Show campaigns
    if result['campaigns']:
        print("\n" + "=" * 80)
        print("ASSOCIATED CAMPAIGNS:")
        print("=" * 80)
        for camp in result['campaigns'][:5]:
            print(f"{camp['name']} ({camp['date']}) - {camp['source']}")
    
    # Show techniques
    if result['techniques']:
        print("\n" + "=" * 80)
        print("ATTACK TECHNIQUES:")
        print("=" * 80)
        for tech in result['techniques'][:10]:
            print(f"{tech['id']}: {tech['name']}")
    
    # Timeline
    timeline = result['timeline']
    if timeline['first_seen'] or timeline['last_seen']:
        print("\n" + "=" * 80)
        print("ACTIVITY TIMELINE:")
        print("=" * 80)
        print(f"First Seen: {timeline['first_seen']}")
        print(f"Last Seen: {timeline['last_seen']}")
        print(f"Activity Span: {timeline['activity_span_days']} days")
    
    print("\n" + "=" * 80)
    print("TEST COMPLETE")
    print("=" * 80)
    
    # Save full results to JSON
    with open('threat_intelligence_test_results.json', 'w') as f:
        # Don't save raw_sources to keep file readable
        result_copy = result.copy()
        result_copy.pop('raw_sources', None)
        json.dump(result_copy, f, indent=2)
    
    print("\nFull results saved to: threat_intelligence_test_results.json")
    
    return result

if __name__ == '__main__':
    test_threat_intelligence()

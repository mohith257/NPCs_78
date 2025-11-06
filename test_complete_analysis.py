"""
Test Complete Analysis Pipeline for IP 45.142.212.61
Check if MITRE intelligence is being generated
"""
import sys
sys.path.insert(0, 'd:\\TICE hackthaon project')

from core.correlator import ThreatCorrelator
from config import Config
import json

def test_complete_analysis():
    """Test complete analysis including MITRE intelligence"""
    
    test_ip = "45.142.212.61"
    
    print("=" * 80)
    print(f"COMPLETE ANALYSIS TEST FOR: {test_ip}")
    print("=" * 80)
    print()
    
    # Initialize correlator
    config = Config()
    correlator = ThreatCorrelator(config.__dict__)
    
    print("Running analysis (this will take 20-30 seconds)...")
    print("-" * 80)
    
    # Analyze IP
    profile = correlator.analyze_ip(test_ip, use_cache=False)
    
    print("\n✓ Analysis complete!")
    print("=" * 80)
    print("MITRE INTELLIGENCE CHECK")
    print("=" * 80)
    
    mitre = profile.mitre_intelligence
    
    print(f"\nFound: {mitre.get('found', False)}")
    print(f"Confidence: {mitre.get('confidence', 'NONE')}")
    print(f"Source: {mitre.get('source', 'N/A')}")
    
    print(f"\nOTX Pulse Count: {mitre.get('otx_pulse_count', 0)}")
    print(f"ThreatFox IOC Count: {mitre.get('threatfox_ioc_count', 0)}")
    print(f"MITRE Group Count: {mitre.get('mitre_group_count', 0)}")
    
    print(f"\nThreat Actors: {len(mitre.get('threat_actors', []))}")
    print(f"Malware Families: {len(mitre.get('malware_families', []))}")
    print(f"Campaigns: {len(mitre.get('campaigns', []))}")
    print(f"Techniques: {len(mitre.get('techniques', []))}")
    
    if mitre.get('found'):
        print("\n" + "=" * 80)
        print("✓ MITRE INTELLIGENCE FOUND!")
        print("=" * 80)
        
        # Show threat actors
        threat_actors = mitre.get('threat_actors', [])
        if threat_actors:
            print(f"\nTHREAT ACTORS ({len(threat_actors)}):")
            for actor in threat_actors[:5]:
                print(f"  - {actor.get('name', 'Unknown')}")
                if actor.get('attribution'):
                    print(f"    Attribution: {actor['attribution']}")
        
        # Show malware
        malware = mitre.get('malware_families', [])
        if malware:
            print(f"\nMALWARE FAMILIES ({len(malware)}):")
            print(f"  {', '.join(malware[:10])}")
        
        # Show campaigns
        campaigns = mitre.get('campaigns', [])
        if campaigns:
            print(f"\nCAMPAIGNS ({len(campaigns)}):")
            for camp in campaigns[:3]:
                print(f"  - {camp.get('name', 'Unknown')}")
        
        print("\n" + "=" * 80)
        print("PDF GENERATION TEST")
        print("=" * 80)
        
        # Test PDF generation
        from reports.pdf_generator import PDFReportGenerator
        pdf_gen = PDFReportGenerator()
        
        profile_dict = profile.to_dict()
        print(f"\nProfile has mitre_intelligence: {'mitre_intelligence' in profile_dict}")
        print(f"mitre_intelligence['found']: {profile_dict.get('mitre_intelligence', {}).get('found', False)}")
        
        try:
            pdf_data = pdf_gen.generate_report(profile_dict)
            print(f"\n✓ PDF generated successfully! Size: {len(pdf_data)} bytes")
            
            # Save for inspection
            with open('debug_mitre_report.pdf', 'wb') as f:
                f.write(pdf_data)
            print("✓ PDF saved as: debug_mitre_report.pdf")
            print("\nCheck this PDF - it should have the MITRE section!")
            
        except Exception as e:
            print(f"\n✗ PDF generation error: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n" + "=" * 80)
        print("✗ NO MITRE INTELLIGENCE FOUND")
        print("=" * 80)
        print("\nDebugging info:")
        print(json.dumps(mitre, indent=2))
        
        # Check raw sources
        if 'raw_sources' in mitre:
            print("\nRAW SOURCES CHECK:")
            raw = mitre['raw_sources']
            
            otx = raw.get('alienvault_otx', {})
            print(f"\nAlienVault OTX:")
            print(f"  Found: {otx.get('found', False)}")
            print(f"  Pulse Count: {otx.get('pulse_count', 0)}")
            print(f"  Threat Groups: {otx.get('threat_groups', [])}")
            
            threatfox = raw.get('threatfox', {})
            print(f"\nThreatFox:")
            print(f"  Found: {threatfox.get('found', False)}")
            print(f"  IOC Count: {threatfox.get('ioc_count', 0)}")

if __name__ == '__main__':
    test_complete_analysis()

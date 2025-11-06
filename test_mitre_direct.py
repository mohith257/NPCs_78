"""
Direct MITRE Intelligence Test
Bypasses all caching and tests MITRE directly
"""
import sys
sys.path.insert(0, 'd:\\TICE hackthaon project')

from mitre.intelligence_correlator import ThreatIntelligenceCorrelator
from reports.pdf_generator import PDFReportGenerator
import json

def test_mitre_direct():
    """Test MITRE intelligence directly"""
    
    test_ip = "45.142.212.61"
    
    print("=" * 80)
    print(f"DIRECT MITRE TEST FOR: {test_ip}")
    print("=" * 80)
    print()
    
    # Direct MITRE intelligence query
    correlator = ThreatIntelligenceCorrelator()
    
    print("Querying threat intelligence sources...")
    result = correlator.analyze_ip(test_ip)
    
    print(f"\nFound: {result['found']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Threat Actors: {len(result['threat_actors'])}")
    print(f"Malware: {len(result['malware_families'])}")
    print(f"OTX Pulses: {result['otx_pulse_count']}")
    print(f"MITRE Groups: {result['mitre_group_count']}")
    
    if result['threat_actors']:
        print("\n" + "=" * 80)
        print("THREAT ACTORS:")
        for actor in result['threat_actors']:
            print(f"  - {actor['name']} (MITRE: {actor['mitre_id']})")
            print(f"    Attribution: {actor['attribution']}")
    
    # Create a minimal profile dict for PDF generation
    profile_dict = {
        'ip_address': test_ip,
        'timestamp': '2025-11-06T20:38:22Z',
        'threat_score': 48.0,
        'risk_level': 'medium',
        'is_malicious': False,
        'confidence': 40,
        'categories': ['Proxy/VPN', 'VPN'],
        'geolocation': {
            'country': 'Moldova',
            'city': 'Chisinau',
            'region': 'Chisinau Municipality',
            'isp': 'Unknown',
            'organization': 'Unknown'
        },
        'network_info': {
            'is_vpn': True,
            'is_proxy': True,
            'is_tor': False,
            'is_hosting': False
        },
        'sources': {
            'abuseipdb': 'Available',
            'ipapi': 'Available',
            'ipqualityscore': 'Available'
        },
        'ports': [],
        'services': [],
        'vulnerabilities': [],
        'mitre_intelligence': result  # ← THE KEY PART
    }
    
    print("\n" + "=" * 80)
    print("PDF GENERATION:")
    print("=" * 80)
    
    pdf_gen = PDFReportGenerator()
    
    print(f"\nChecking mitre_intelligence in profile_dict:")
    print(f"  Found: {profile_dict['mitre_intelligence']['found']}")
    print(f"  Threat Actors: {len(profile_dict['mitre_intelligence']['threat_actors'])}")
    
    try:
        pdf_data = pdf_gen.generate_report(profile_dict)
        
        filename = 'FINAL_TEST_MITRE.pdf'
        with open(filename, 'wb') as f:
            f.write(pdf_data)
        
        print(f"\n✓ PDF Generated: {filename}")
        print(f"✓ Size: {len(pdf_data)} bytes")
        print(f"\n{'=' * 80}")
        print("OPEN THIS PDF AND CHECK IF MITRE SECTION APPEARS!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_mitre_direct()

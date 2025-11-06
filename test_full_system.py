"""
End-to-End Test: Complete Threat Intelligence System
Tests the full stack from API to PDF generation
"""
import sys
sys.path.insert(0, 'd:\\TICE hackthaon project')

from app import app
import json
import os

def test_full_system():
    """Test complete system with known IPs"""
    
    print("=" * 80)
    print("END-TO-END THREAT INTELLIGENCE SYSTEM TEST")
    print("=" * 80)
    print()
    
    # Test IPs
    test_ips = [
        '8.8.8.8',  # Clean IP (Google DNS)
        '1.1.1.1',  # Clean IP (Cloudflare DNS)
    ]
    
    with app.test_client() as client:
        for ip in test_ips:
            print(f"\nTesting IP: {ip}")
            print("-" * 80)
            
            # 1. Test analysis endpoint
            print("1. Testing /api/analyze endpoint...")
            response = client.post('/api/analyze', 
                                   data=json.dumps({'ip_address': ip}),
                                   content_type='application/json')
            
            if response.status_code == 200:
                data = response.get_json()
                print(f"   ✓ Analysis successful")
                print(f"   Threat Score: {data.get('threat_score', 0)}")
                print(f"   Risk Level: {data.get('risk_level', 'unknown')}")
                print(f"   MITRE Intelligence Found: {data.get('mitre_intelligence', {}).get('found', False)}")
                
                # Check MITRE intelligence
                mitre = data.get('mitre_intelligence', {})
                if mitre.get('found'):
                    print(f"\n   MITRE ATT&CK Intelligence:")
                    print(f"   - Confidence: {mitre.get('confidence', 'NONE')}")
                    print(f"   - Threat Actors: {len(mitre.get('threat_actors', []))}")
                    print(f"   - Malware Families: {len(mitre.get('malware_families', []))}")
                    print(f"   - Campaigns: {len(mitre.get('campaigns', []))}")
                    print(f"   - OTX Pulses: {mitre.get('otx_pulse_count', 0)}")
                    print(f"   - ThreatFox IOCs: {mitre.get('threatfox_ioc_count', 0)}")
                    print(f"   - MITRE Groups: {mitre.get('mitre_group_count', 0)}")
            else:
                print(f"   ✗ Analysis failed: {response.status_code}")
            
            # 2. Test PDF generation
            print("\n2. Testing /api/download-report endpoint...")
            response = client.get(f'/api/download-report/{ip}')
            
            if response.status_code == 200:
                print(f"   ✓ PDF generation successful")
                print(f"   Content-Type: {response.content_type}")
                print(f"   PDF Size: {len(response.data)} bytes")
                
                # Save PDF for manual inspection
                pdf_filename = f'test_report_{ip.replace(".", "_")}.pdf'
                with open(pdf_filename, 'wb') as f:
                    f.write(response.data)
                print(f"   ✓ PDF saved to: {pdf_filename}")
            else:
                print(f"   ✗ PDF generation failed: {response.status_code}")
            
            print()
    
    print("=" * 80)
    print("END-TO-END TEST COMPLETE")
    print("=" * 80)
    print("\nCheck the generated PDF files to verify MITRE intelligence is displayed correctly.")

if __name__ == '__main__':
    test_full_system()

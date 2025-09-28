import xml.etree.ElementTree as ET
import json
from datetime import datetime

class XMLParser:
    def __init__(self, xml_file):
        self.xml_file = xml_file
        self.transactions = []
    
    def parse_xml_to_json(self):
        """Parse XML file and convert to JSON format"""
        try:
            tree = ET.parse(self.xml_file)
            root = tree.getroot()
            
            for i, sms in enumerate(root.findall('sms'), 1):
                transaction = {
                    'id': i,
                    'protocol': sms.get('protocol', ''),
                    'address': sms.get('address', ''),
                    'date': sms.get('date', ''),
                    'type': sms.get('type', ''),
                    'subject': sms.get('subject', ''),
                    'body': sms.get('body', ''),
                    'toa': sms.get('toa', ''),
                    'sc_toa': sms.get('sc_toa', ''),
                    'service_center': sms.get('service_center', ''),
                    'read': sms.get('read', ''),
                    'status': sms.get('status', ''),
                    'locked': sms.get('locked', ''),
                    'readable_date': sms.get('readable_date', '')
                }
                self.transactions.append(transaction)
            
            return self.transactions
            
        except ET.ParseError as e:
            print(f"Error parsing XML: {e}")
            return []
        except FileNotFoundError:
            print(f"File {self.xml_file} not found")
            return []
    
    def save_to_json(self, output_file='transactions.json'):
        """Save parsed data to JSON file"""
        with open(output_file, 'w') as f:
            json.dump(self.transactions, f, indent=2)
        print(f"Data saved to {output_file}")
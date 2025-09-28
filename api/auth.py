import base64
from typing import Tuple, Optional, Dict

class BasicAuth:
    def __init__(self):
        # In production, store these securely (database, environment variables)
        self.valid_credentials = {
            'admin': 'password123',
            'user': 'userpass',
            'developer': 'devpass'
        }
    
    def decode_auth_header(self, auth_header: str) -> Optional[Tuple[str, str]]:
        """Decode Basic Authentication header"""
        if not auth_header or not auth_header.startswith('Basic '):
            return None
        
        try:
            # Remove 'Basic ' prefix and decode
            encoded_credentials = auth_header[6:]
            decoded_bytes = base64.b64decode(encoded_credentials)
            decoded_string = decoded_bytes.decode('utf-8')
            
            # Split username:password
            if ':' in decoded_string:
                username, password = decoded_string.split(':', 1)
                return username, password
            
        except Exception:
            return None
        
        return None
    
    def authenticate(self, auth_header: str) -> bool:
        """Validate credentials"""
        credentials = self.decode_auth_header(auth_header)
        
        if not credentials:
            return False
        
        username, password = credentials
        return (username in self.valid_credentials and 
                self.valid_credentials[username] == password)
    
    def get_unauthorized_response(self) -> Tuple[int, Dict[str, str], str]:
        """Return 401 Unauthorized response"""
        headers = {
            'Content-Type': 'application/json',
            'WWW-Authenticate': 'Basic realm="API Access"'
        }
        body = '{"error": "Unauthorized", "message": "Valid credentials required"}'
        return 401, headers, body
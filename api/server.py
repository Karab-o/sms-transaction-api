import json
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from auth import BasicAuth
from transaction_manager import TransactionManager

class APIHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.auth = BasicAuth()
        self.transaction_manager = TransactionManager('data/modified_sms_v2.xml')
        super().__init__(*args, **kwargs)
    
    def _send_response(self, status_code: int, data: dict, headers: dict = None):
        """Send JSON response"""
        if headers is None:
            headers = {}
        
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        
        for key, value in headers.items():
            self.send_header(key, value)
        
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode())
    
    def _authenticate_request(self) -> bool:
        """Check authentication for protected endpoints"""
        auth_header = self.headers.get('Authorization', '')
        return self.auth.authenticate(auth_header)
    
    def _send_unauthorized(self):
        """Send 401 Unauthorized response"""
        status, headers, body = self.auth.get_unauthorized_response()
        self.send_response(status)
        for key, value in headers.items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body.encode())
    
    def do_GET(self):
        """Handle GET requests"""
        if not self._authenticate_request():
            self._send_unauthorized()
            return
        
        if self.path == '/transactions':
            # Get all transactions
            transactions = self.transaction_manager.get_all_transactions()
            self._send_response(200, {
                'transactions': transactions,
                'count': len(transactions)
            })
        
        elif self.path.startswith('/transactions/'):
            # Get specific transaction
            try:
                transaction_id = int(self.path.split('/')[-1])
                transaction = self.transaction_manager.get_transaction_by_id(transaction_id)
                
                if transaction:
                    self._send_response(200, {'transaction': transaction})
                else:
                    self._send_response(404, {'error': 'Transaction not found'})
            
            except ValueError:
                self._send_response(400, {'error': 'Invalid transaction ID'})
        
        else:
            self._send_response(404, {'error': 'Endpoint not found'})
    
    def do_POST(self):
        """Handle POST requests"""
        if not self._authenticate_request():
            self._send_unauthorized()
            return
        
        if self.path == '/transactions':
            try:
                # Read request body
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                transaction_data = json.loads(post_data.decode())
                
                # Create new transaction
                new_transaction = self.transaction_manager.create_transaction(transaction_data)
                self._send_response(201, {
                    'message': 'Transaction created successfully',
                    'transaction': new_transaction
                })
            
            except json.JSONDecodeError:
                self._send_response(400, {'error': 'Invalid JSON data'})
            except Exception as e:
                self._send_response(500, {'error': f'Internal server error: {str(e)}'})
        
        else:
            self._send_response(404, {'error': 'Endpoint not found'})
    
    def do_PUT(self):
        """Handle PUT requests"""
        if not self._authenticate_request():
            self._send_unauthorized()
            return
        
        if self.path.startswith('/transactions/'):
            try:
                transaction_id = int(self.path.split('/')[-1])
                
                # Read request body
                content_length = int(self.headers['Content-Length'])
                put_data = self.rfile.read(content_length)
                update_data = json.loads(put_data.decode())
                
                # Update transaction
                updated_transaction = self.transaction_manager.update_transaction(transaction_id, update_data)
                
                if updated_transaction:
                    self._send_response(200, {
                        'message': 'Transaction updated successfully',
                        'transaction': updated_transaction
                    })
                else:
                    self._send_response(404, {'error': 'Transaction not found'})
            
            except ValueError:
                self._send_response(400, {'error': 'Invalid transaction ID'})
            except json.JSONDecodeError:
                self._send_response(400, {'error': 'Invalid JSON data'})
            except Exception as e:
                self._send_response(500, {'error': f'Internal server error: {str(e)}'})
        
        else:
            self._send_response(404, {'error': 'Endpoint not found'})
    
    def do_DELETE(self):
        """Handle DELETE requests"""
        if not self._authenticate_request():
            self._send_unauthorized()
            return
        
        if self.path.startswith('/transactions/'):
            try:
                transaction_id = int(self.path.split('/')[-1])
                
                # Delete transaction
                deleted = self.transaction_manager.delete_transaction(transaction_id)
                
                if deleted:
                    self._send_response(200, {'message': 'Transaction deleted successfully'})
                else:
                    self._send_response(404, {'error': 'Transaction not found'})
            
            except ValueError:
                self._send_response(400, {'error': 'Invalid transaction ID'})
            except Exception as e:
                self._send_response(500, {'error': f'Internal server error: {str(e)}'})
        
        else:
            self._send_response(404, {'error': 'Endpoint not found'})

def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, APIHandler)
    print(f"Server running on http://localhost:{port}")
    print("Available endpoints:")
    print("  GET /transactions - List all transactions")
    print("  GET /transactions/{id} - Get specific transaction")
    print("  POST /transactions - Create new transaction")
    print("  PUT /transactions/{id} - Update transaction")
    print("  DELETE /transactions/{id} - Delete transaction")
    print("\nCredentials: admin:password123, user:userpass, developer:devpass")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.server_close()

if __name__ == '__main__':
    run_server()
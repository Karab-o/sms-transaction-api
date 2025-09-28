import json
from typing import List, Dict, Any, Optional
from dsa.data_parser import XMLParser

class TransactionManager:
    def __init__(self, xml_file: str):
        parser = XMLParser(xml_file)
        self.transactions = parser.parse_xml_to_json()
        self.next_id = max([t['id'] for t in self.transactions], default=0) + 1
    
    def get_all_transactions(self) -> List[Dict[str, Any]]:
        """Get all transactions"""
        return self.transactions
    
    def get_transaction_by_id(self, transaction_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific transaction by ID"""
        for transaction in self.transactions:
            if transaction['id'] == transaction_id:
                return transaction
        return None
    
    def create_transaction(self, transaction_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new transaction"""
        new_transaction = {
            'id': self.next_id,
            **transaction_data
        }
        self.transactions.append(new_transaction)
        self.next_id += 1
        return new_transaction
    
    def update_transaction(self, transaction_id: int, update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Update an existing transaction"""
        for i, transaction in enumerate(self.transactions):
            if transaction['id'] == transaction_id:
                # Update fields while keeping the ID
                updated_transaction = {**transaction, **update_data, 'id': transaction_id}
                self.transactions[i] = updated_transaction
                return updated_transaction
        return None
    
    def delete_transaction(self, transaction_id: int) -> bool:
        """Delete a transaction"""
        for i, transaction in enumerate(self.transactions):
            if transaction['id'] == transaction_id:
                del self.transactions[i]
                return True
        return False
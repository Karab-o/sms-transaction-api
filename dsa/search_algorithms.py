import time
from typing import List, Dict, Any, Optional

class SearchAlgorithms:
    def __init__(self, transactions: List[Dict[str, Any]]):
        self.transactions = transactions
        self.transaction_dict = {t['id']: t for t in transactions}
    
    def linear_search(self, transaction_id: int) -> Optional[Dict[str, Any]]:
        """Linear search through the list"""
        start_time = time.time()
        
        for transaction in self.transactions:
            if transaction['id'] == transaction_id:
                end_time = time.time()
                return {
                    'transaction': transaction,
                    'search_time': end_time - start_time,
                    'method': 'linear_search'
                }
        
        end_time = time.time()
        return {
            'transaction': None,
            'search_time': end_time - start_time,
            'method': 'linear_search'
        }
    
    def dictionary_lookup(self, transaction_id: int) -> Optional[Dict[str, Any]]:
        """Dictionary lookup by key"""
        start_time = time.time()
        
        transaction = self.transaction_dict.get(transaction_id)
        
        end_time = time.time()
        return {
            'transaction': transaction,
            'search_time': end_time - start_time,
            'method': 'dictionary_lookup'
        }
    
    def binary_search(self, transaction_id: int) -> Optional[Dict[str, Any]]:
        """Binary search (requires sorted list)"""
        start_time = time.time()
        
        # Sort transactions by ID for binary search
        sorted_transactions = sorted(self.transactions, key=lambda x: x['id'])
        
        left, right = 0, len(sorted_transactions) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if sorted_transactions[mid]['id'] == transaction_id:
                end_time = time.time()
                return {
                    'transaction': sorted_transactions[mid],
                    'search_time': end_time - start_time,
                    'method': 'binary_search'
                }
            elif sorted_transactions[mid]['id'] < transaction_id:
                left = mid + 1
            else:
                right = mid - 1
        
        end_time = time.time()
        return {
            'transaction': None,
            'search_time': end_time - start_time,
            'method': 'binary_search'
        }
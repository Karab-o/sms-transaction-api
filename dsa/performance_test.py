import statistics
from search_algorithms import SearchAlgorithms
from data_parser import XMLParser

class PerformanceTest:
    def __init__(self, xml_file):
        parser = XMLParser(xml_file)
        self.transactions = parser.parse_xml_to_json()
        self.searcher = SearchAlgorithms(self.transactions)
    
    def run_performance_test(self, num_tests=20):
        """Run performance comparison between search methods"""
        test_ids = [t['id'] for t in self.transactions[:num_tests]]
        
        linear_times = []
        dict_times = []
        binary_times = []
        
        print(f"Running performance test with {num_tests} searches...")
        print("-" * 50)
        
        for test_id in test_ids:
            # Linear search
            linear_result = self.searcher.linear_search(test_id)
            linear_times.append(linear_result['search_time'])
            
            # Dictionary lookup
            dict_result = self.searcher.dictionary_lookup(test_id)
            dict_times.append(dict_result['search_time'])
            
            # Binary search
            binary_result = self.searcher.binary_search(test_id)
            binary_times.append(binary_result['search_time'])
        
        # Calculate statistics
        results = {
            'linear_search': {
                'avg_time': statistics.mean(linear_times),
                'min_time': min(linear_times),
                'max_time': max(linear_times),
                'total_time': sum(linear_times)
            },
            'dictionary_lookup': {
                'avg_time': statistics.mean(dict_times),
                'min_time': min(dict_times),
                'max_time': max(dict_times),
                'total_time': sum(dict_times)
            },
            'binary_search': {
                'avg_time': statistics.mean(binary_times),
                'min_time': min(binary_times),
                'max_time': max(binary_times),
                'total_time': sum(binary_times)
            }
        }
        
        self.print_results(results, num_tests)
        return results
    
    def print_results(self, results, num_tests):
        print(f"Performance Test Results ({num_tests} searches)")
        print("=" * 60)
        
        for method, stats in results.items():
            print(f"{method.upper().replace('_', ' ')}")
            print(f"  Average time: {stats['avg_time']:.8f} seconds")
            print(f"  Min time: {stats['min_time']:.8f} seconds")
            print(f"  Max time: {stats['max_time']:.8f} seconds")
            print(f"  Total time: {stats['total_time']:.8f} seconds")
            print()

if __name__ == "__main__":
    test = PerformanceTest('data/modified_sms_v2.xml')
    test.run_performance_test()
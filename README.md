# SMS Transaction REST API

A secure REST API for managing SMS transaction data from a mobile money service, built with Python's built-in `http.server` module.

## Features

- ✅ RESTful API design principles
- ✅ Error handling and validation
- ✅ Performance testing and analysis

## Project Structure

```
sms-transaction-api/
├── api/
│   ├── server.py              # Main API server
│   ├── auth.py                # Authentication module
│   └── transaction_manager.py # Transaction CRUD operations
├── dsa/
│   ├── data_parser.py         # XML parsing functionality
│   ├── search_algorithms.py   # Search algorithm implementations
│   └── performance_test.py    # Performance testing and comparison
├── docs/
│   └── api_docs.md           # Complete API documentation
├── screenshots/              # API testing screenshots
├── data/
│   └── modified_sms_v2.xml   # SMS data file (place your XML here)
├── README.md                 # This file
└── requirements.txt          # Python dependencies (optional)
```

## Quick Start

### Prerequisites

- Python 3.7 or higher
- Your `modified_sms_v2.xml` file

### Installation

1. **Clone or download the project files**
2. **Place your XML file:**
   ```bash
   mkdir data
   # Copy your modified_sms_v2.xml file to the data/ folder
   ```

3. **Set up the project structure:**
   ```bash
   mkdir -p api dsa docs screenshots
   ```

### Running the Application

1. **Test the data parsing and performance:**
   ```bash
   cd dsa
   python performance_test.py
   ```

2. **Start the API server:**
   ```bash
   cd api
   python server.py
   ```
   
   The server will start on `http://localhost:8000`

3. **Test the API:**
   ```bash
   # Test authentication (should return 401)
   curl -X GET http://localhost:8000/transactions
   
   # Test with valid credentials
   curl -X GET http://localhost:8000/transactions -u admin:password123
   ```

## API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/transactions` | Get all transactions | ✅ |
| GET | `/transactions/{id}` | Get specific transaction | ✅ |
| POST | `/transactions` | Create new transaction | ✅ |
| PUT | `/transactions/{id}` | Update transaction | ✅ |
| DELETE | `/transactions/{id}` | Delete transaction | ✅ |

## Authentication

The API uses Basic Authentication. Valid credentials:

- **admin:password123** (full access)
- **user:userpass** (full access)
- **developer:devpass** (full access)

## Usage Examples

### Get All Transactions
```bash
curl -X GET http://localhost:8000/transactions \
  -u admin:password123
```

### Create New Transaction
```bash
curl -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -u admin:password123 \
  -d '{
    "address": "+1234567890",
    "body": "Payment received: $100.00",
    "type": "1",
    "protocol": "0"
  }'
```

### Update Transaction
```bash
curl -X PUT http://localhost:8000/transactions/1 \
  -H "Content-Type: application/json" \
  -u admin:password123 \
  -d '{"body": "Updated payment message"}'
```

### Delete Transaction
```bash
curl -X DELETE http://localhost:8000/transactions/1 \
  -u admin:password123
```

## Performance Analysis Results

The application compares three search algorithms:

1. **Linear Search** - O(n) time complexity
2. **Dictionary Lookup** - O(1) average time complexity
3. **Binary Search** - O(log n) time complexity

### Expected Results (20 searches):
- **Dictionary Lookup**: ~0.00001 seconds (fastest)
- **Binary Search**: ~0.00005 seconds (fast)
- **Linear Search**: ~0.0001 seconds (slowest for large datasets)

**Why Dictionary Lookup is Fastest:**
- Direct key-based access using hash tables
- Constant time complexity O(1) for lookups
- No iteration or comparison needed

## Testing

### Manual Testing with curl

1. **Test Authentication Failure:**
   ```bash
   curl -X GET http://localhost:8000/transactions
   # Expected: 401 Unauthorized
   ```

2. **Test Successful Authentication:**
   ```bash
   curl -X GET http://localhost:8000/transactions -u admin:password123
   # Expected: 200 OK with transaction list
   ```

3. **Test CRUD Operations:**
   ```bash
   # Create
   curl -X POST http://localhost:8000/transactions \
     -H "Content-Type: application/json" \
     -u admin:password123 \
     -d '{"address": "+1234", "body": "Test"}'
   
   # Read
   curl -X GET http://localhost:8000/transactions/1 -u admin:password123
   
   # Update
   curl -X PUT http://localhost:8000/transactions/1 \
     -H "Content-Type: application/json" \
     -u admin:password123 \
     -d '{"body": "Updated"}'
   
   # Delete
   curl -X DELETE http://localhost:8000/transactions/1 -u admin:password123
   ```

### Testing with Postman

1. Import the following settings:
   - **Base URL**: `http://localhost:8000`
   - **Authorization Type**: Basic Auth
   - **Username**: `admin`
   - **Password**: `password123`

2. Test each endpoint and take screenshots for your assignment submission.

## Security Analysis

### Current Implementation (Basic Authentication)

**Strengths:**
- Simple to implement and understand
- Widely supported by tools and browsers
- No additional dependencies required

**Weaknesses:**
- Credentials are only base64 encoded (easily decoded)
- No session management or token expiration
- Vulnerable to man-in-the-middle attacks without HTTPS
- Credentials sent with every request
- No built-in rate limiting

### Recommended Security Improvements

1. **JWT (JSON Web Tokens)**
   - Stateless authentication
   - Token expiration
   - Digital signatures for integrity
   - Can include user roles and permissions

2. **OAuth 2.0**
   - Industry standard authorization framework
   - Support for different grant types
   - Better for third-party integrations
   - Centralized authentication

3. **API Keys**
   - Simple alternative to Basic Auth
   - Easier to revoke and rotate
   - Can be scoped to specific operations
   - Better audit trails

4. **Additional Security Measures**
   - HTTPS encryption for data in transit
   - Rate limiting to prevent abuse
   - Input validation and sanitization
   - Comprehensive logging and monitoring
   - CORS (Cross-Origin Resource Sharing) configuration

## File Descriptions

### Core API Files

- **`api/server.py`** - Main HTTP server with routing and request handling
- **`api/auth.py`** - Basic Authentication implementation and validation
- **`api/transaction_manager.py`** - CRUD operations for transaction management

### Data Processing Files

- **`dsa/data_parser.py`** - XML parsing and JSON conversion functionality
- **`dsa/search_algorithms.py`** - Implementation of different search methods
- **`dsa/performance_test.py`** - Performance comparison and benchmarking

### Documentation

- **`docs/api_docs.md`** - Complete API documentation with examples
- **`README.md`** - Project setup and usage instructions

## Assignment Deliverables Checklist

- [ ] **GitHub Repository Structure**
  - [ ] api/ folder with server implementation
  - [ ] dsa/ folder with parsing and algorithm code
  - [ ] docs/ folder with API documentation
  - [ ] screenshots/ folder with test evidence
  - [ ] README.md with setup instructions

- [ ] **Code Implementation**
  - [ ] XML parsing to JSON conversion
  - [ ] All CRUD endpoints (GET, POST, PUT, DELETE)
  - [ ] Basic Authentication implementation
  - [ ] Linear search and dictionary lookup comparison
  - [ ] Error handling and validation

- [ ] **Testing Evidence**
  - [ ] Screenshots of successful GET with authentication
  - [ ] Screenshots of 401 Unauthorized responses
  - [ ] Screenshots of successful POST, PUT, DELETE operations
  - [ ] Performance test results

- [ ] **Documentation**
  - [ ] Complete API documentation with examples
  - [ ] Security analysis and recommendations
  - [ ] Performance comparison results
  - [ ] Setup and usage instructions

## Troubleshooting

### Common Issues

1. **"File not found" error:**
   - Ensure `modified_sms_v2.xml` is in the `data/` folder
   - Check file path in the code matches your structure

2. **"Port already in use" error:**
   - Change the port in `server.py`: `run_server(port=8001)`
   - Or kill the process using port 8000

3. **Authentication not working:**
   - Ensure credentials are base64 encoded properly
   - Check for typos in username:password combination
   - Verify Authorization header format: `Basic <encoded_credentials>`

4. **JSON parsing errors:**
   - Ensure Content-Type header is set to `application/json`
   - Validate JSON syntax before sending requests
   - Check for proper escaping of special characters

### Running Performance Tests

```bash
cd dsa
python performance_test.py
```

This will output detailed timing information for all three search methods.

## Contributing

This is an academic assignment project. For improvements or bug fixes:

1. Test your changes thoroughly
2. Update documentation as needed
3. Follow the existing code structure and style

## License

This project is created for educational purposes as part of an academic assignment. Complete CRUD operations (Create, Read, Update, Delete)
- ✅ Basic Authentication security
- ✅ XML to JSON data parsing
- ✅ Performance comparison of search algorithms
- ✅ Comprehensive API documentation
- ✅
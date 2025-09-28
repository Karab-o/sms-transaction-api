# SMS Transaction REST API Documentation

## Overview
This REST API provides access to SMS transaction data from a mobile money service. All endpoints require Basic Authentication.

## Base URL
```
http://localhost:8000
```

## Authentication
All endpoints require Basic Authentication. Include credentials in the Authorization header:
```
Authorization: Basic <base64(username:password)>
```

**Valid Credentials:**
- `admin:password123`
- `user:userpass`
- `developer:devpass`

## Endpoints

### 1. Get All Transactions

**Endpoint:** `GET /transactions`

**Description:** Retrieve all SMS transactions

**Request Headers:**
```
Authorization: Basic YWRtaW46cGFzc3dvcmQxMjM=
```

**Request Example:**
```bash
curl -X GET http://localhost:8000/transactions -u admin:password123
```

**Success Response (200 OK):**
```json
{
  "transactions": [
    {
      "id": 1,
      "protocol": "0",
      "address": "+1234567890",
      "date": "1623456789000",
      "type": "1",
      "subject": null,
      "body": "Transaction completed successfully",
      "toa": null,
      "sc_toa": null,
      "service_center": null,
      "read": "1",
      "status": "-1",
      "locked": "0",
      "readable_date": "Jun 11, 2021 3:33:09 PM"
    }
  ],
  "count": 1
}
```

**Error Responses:**
- `401 Unauthorized` - Invalid or missing credentials

---

### 2. Get Single Transaction

**Endpoint:** `GET /transactions/{id}`

**Description:** Retrieve a specific transaction by ID

**Parameters:**
- `id` (integer) - Transaction ID

**Request Example:**
```bash
curl -X GET http://localhost:8000/transactions/1 -u admin:password123
```

**Success Response (200 OK):**
```json
{
  "transaction": {
    "id": 1,
    "protocol": "0",
    "address": "+1234567890",
    "date": "1623456789000",
    "type": "1",
    "subject": null,
    "body": "Transaction completed successfully",
    "toa": null,
    "sc_toa": null,
    "service_center": null,
    "read": "1",
    "status": "-1",
    "locked": "0",
    "readable_date": "Jun 11, 2021 3:33:09 PM"
  }
}
```

**Error Responses:**
- `400 Bad Request` - Invalid transaction ID format
- `401 Unauthorized` - Invalid or missing credentials
- `404 Not Found` - Transaction not found

---

### 3. Create New Transaction

**Endpoint:** `POST /transactions`

**Description:** Create a new SMS transaction

**Request Headers:**
```
Content-Type: application/json
Authorization: Basic YWRtaW46cGFzc3dvcmQxMjM=
```

**Request Body:**
```json
{
  "address": "+1234567890",
  "body": "New transaction message",
  "type": "1",
  "protocol": "0",
  "read": "0",
  "status": "-1",
  "locked": "0"
}
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -u admin:password123 \
  -d '{
    "address": "+1234567890",
    "body": "Payment received: $50.00",
    "type": "1",
    "protocol": "0"
  }'
```

**Success Response (201 Created):**
```json
{
  "message": "Transaction created successfully",
  "transaction": {
    "id": 25,
    "address": "+1234567890",
    "body": "Payment received: $50.00",
    "type": "1",
    "protocol": "0",
    "date": "",
    "subject": "",
    "toa": "",
    "sc_toa": "",
    "service_center": "",
    "read": "",
    "status": "",
    "locked": "",
    "readable_date": ""
  }
}
```

**Error Responses:**
- `400 Bad Request` - Invalid JSON data
- `401 Unauthorized` - Invalid or missing credentials
- `500 Internal Server Error` - Server error

---

### 4. Update Transaction

**Endpoint:** `PUT /transactions/{id}`

**Description:** Update an existing transaction

**Parameters:**
- `id` (integer) - Transaction ID to update

**Request Headers:**
```
Content-Type: application/json
Authorization: Basic YWRtaW46cGFzc3dvcmQxMjM=
```

**Request Body:**
```json
{
  "body": "Updated transaction message",
  "read": "1",
  "status": "0"
}
```

**Request Example:**
```bash
curl -X PUT http://localhost:8000/transactions/1 \
  -H "Content-Type: application/json" \
  -u admin:password123 \
  -d '{
    "body": "Updated: Payment confirmed",
    "read": "1"
  }'
```

**Success Response (200 OK):**
```json
{
  "message": "Transaction updated successfully",
  "transaction": {
    "id": 1,
    "protocol": "0",
    "address": "+1234567890",
    "date": "1623456789000",
    "type": "1",
    "subject": null,
    "body": "Updated: Payment confirmed",
    "toa": null,
    "sc_toa": null,
    "service_center": null,
    "read": "1",
    "status": "-1",
    "locked": "0",
    "readable_date": "Jun 11, 2021 3:33:09 PM"
  }
}
```

**Error Responses:**
- `400 Bad Request` - Invalid transaction ID or JSON data
- `401 Unauthorized` - Invalid or missing credentials
- `404 Not Found` - Transaction not found
- `500 Internal Server Error` - Server error

---

### 5. Delete Transaction

**Endpoint:** `DELETE /transactions/{id}`

**Description:** Delete a transaction

**Parameters:**
- `id` (integer) - Transaction ID to delete

**Request Example:**
```bash
curl -X DELETE http://localhost:8000/transactions/1 -u admin:password123
```

**Success Response (200 OK):**
```json
{
  "message": "Transaction deleted successfully"
}
```

**Error Responses:**
- `400 Bad Request` - Invalid transaction ID format
- `401 Unauthorized` - Invalid or missing credentials
- `404 Not Found` - Transaction not found
- `500 Internal Server Error` - Server error

---

## Error Codes Summary

| Status Code | Description |
|-------------|-------------|
| 200 OK | Request successful |
| 201 Created | Resource created successfully |
| 400 Bad Request | Invalid request data or parameters |
| 401 Unauthorized | Authentication required or invalid |
| 404 Not Found | Resource not found |
| 500 Internal Server Error | Server error |

## Data Structure

**Transaction Object:**
```json
{
  "id": "integer (auto-generated)",
  "protocol": "string",
  "address": "string (phone number)",
  "date": "string (timestamp)",
  "type": "string",
  "subject": "string",
  "body": "string (SMS content)",
  "toa": "string",
  "sc_toa": "string", 
  "service_center": "string",
  "read": "string (0/1)",
  "status": "string",
  "locked": "string (0/1)",
  "readable_date": "string (human readable date)"
}
```

## Testing with Postman

1. **Set Authorization:**
   - Type: Basic Auth
   - Username: `admin`
   - Password: `password123`

2. **Set Headers:**
   - `Content-Type: application/json` (for POST/PUT requests)

3. **Test Sequence:**
   - GET all transactions
   - GET specific transaction
   - POST new transaction
   - PUT update transaction
   - DELETE transaction

## Security Considerations

**Current Implementation (Basic Auth):**
- ✅ Simple to implement and test
- ❌ Credentials sent with every request
- ❌ Base64 encoding is easily reversible
- ❌ No session management or expiration
- ❌ Vulnerable to interception

**Recommended Improvements:**
- **JWT Tokens:** Stateless, secure, includes expiration
- **OAuth 2.0:** Industry standard for authorization
- **HTTPS:** Encrypt data in transit
- **Rate Limiting:** Prevent abuse
- **API Keys:** Better than basic auth for API access
- **Input Validation:** Sanitize all inputs
- **Logging & Monitoring:** Track API usage and security events
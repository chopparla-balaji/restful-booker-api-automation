# Restful Booker API Automation Framework

![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue) ![Pytest 9.0+](https://img.shields.io/badge/Pytest-9.0+-green) ![Requests 2.32+](https://img.shields.io/badge/Requests-2.32+-orange) ![Type Hints 100%](https://img.shields.io/badge/Type%20Hints-100%25-brightgreen) ![License MIT](https://img.shields.io/badge/License-MIT-yellow)

A production-grade REST API test automation framework with clean layered architecture, comprehensive type safety, and professional error handling.

## Key Features

- **Layered Architecture** — Clean separation: Test → Orchestration → Validation → Service → Response validation
- **Session-Based Auth** — Single sign-on per run, token reused across all tests
- **Request/Response Validation** — Pre-flight (before API call) and post-flight (after response) validation
- **Centralized Config & Errors** — Externalized configuration and centralized error messages
- **Type-Safe Code** — 100% type hints, comprehensive validation, type aliases
- **Comprehensive Tests** — All CRUD operations, data validation, E2E scenarios

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.11+ |
| Test Runner | Pytest 9.0+ |
| HTTP Client | Requests 2.32+ |
| Config | python-dotenv 1.2+ |

---

## Project Structure

```
restful-booker-api-automation/
├── authentication/          # Auth service - generates API token
├── rest_api/               # Orchestration layer
├── services/               # HTTP operations (GET, POST, PUT, PATCH, DELETE)
├── validations/            # Request & response validation layers
├── error_messages/         # Centralized error messages
├── utils/                  # Config, constants, endpoints, type checking
├── tests/                  # Test cases - all CRUD operations
├── conftest.py            # Pytest fixtures (auth_session)
├── pytest.ini             # Pytest configuration
├── requirements.txt       # Dependencies
├── .flake8                # Flake8 config (max-line-length = 88, matches black)
├── environments.env       # Configuration (not committed)
└── README.md             # This file
```

> Each package directory contains an `__init__.py` for proper module resolution.

## Quick Start

### Prerequisites
- Python 3.11+
- pip

### Installation

```bash
git clone https://github.com/chopparla-balaji/restful-booker-api-automation.git
cd restful-booker-api-automation
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Configuration

```bash
cp environments.env.example environments.env
# Edit environments.env with your credentials:
# BASE_URL=https://restful-booker.herokuapp.com
# TEST_USERNAME=admin
# PASSWORD=password123
```

### Run Tests

```bash
pytest              # Run all tests
pytest -v          # Verbose output
pytest tests/test_get_bookings.py  # Specific file
```

## Architecture

**5-Layer Design:**
1. Test Layer → 2. Orchestration → 3. Request Validation → 4. Service (HTTP) → 5. Response Validation

**Data Flow:** `Test → RestApis → RequestLayer (validate) → Bookings (HTTP) → ResponseLayer (validate) → Response`

## Code Quality

- ✅ 100% type hint coverage
- ✅ Centralized error messages
- ✅ No bare except, no mutable defaults, no circular imports
- ✅ PEP 8 compliant naming
- ✅ Proper None comparisons (is/is not)

## Usage Example

## CI/CD

This framework is configured for Jenkins pipeline execution. See the deployment configuration:

**[restful-booker-api-deployment](https://github.com/chopparla-balaji/restful-booker-api-deployment)**

---

```python
    def test_create_bookings(self, auth_session: requests.Session) -> None:
        request_body: StringAnyDict = {
            "firstname": TestData.first_name,
            "lastname": TestData.last_name,
            "totalprice": TestData.total_price,
            "depositpaid": TestData.deposit_paid,
            "bookingdates": {
                "checkin": TestData.check_in,
                "checkout": TestData.check_out,
            },
            "additionalneeds": TestData.additional_needs,
        }
        rest_api = RestApis(auth_session)
        response = rest_api.post_request(
            Endpoints.BOOKING_CREATE, request_body, {}, Headers.headers
        )
        assert isinstance(response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert request_body == response.get(
            BOOKING
        ), TestLayerErrors.REQUEST_RESPONSE_MISMATCH
        assert BOOKING_ID in response, TestLayerErrors.ID_REQUIRED
        assert isinstance(
            response.get(BOOKING_ID), int
        ), TestLayerErrors.INVALID_ID_TYPE
        get_response = rest_api.get_request(
            Endpoints.BOOKING_ID.format(response.get(BOOKING_ID))
        )
        assert isinstance(response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert request_body == get_response, TestLayerErrors.REQUEST_RESPONSE_MISMATCH
```

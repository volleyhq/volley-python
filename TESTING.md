# Testing Guide

This document explains how to run and write tests for the Volley Python SDK.

## Test Structure

The SDK includes two types of tests:

1. **Unit Tests** - Use mocks, no API credentials required
2. **Integration Tests** - Make real API calls, require API token

## Running Tests

### Prerequisites

- Python 3.8 or higher
- pip or poetry

### Installation

```bash
# Install the package in development mode with test dependencies
pip install -e ".[dev]"

# Or with poetry
poetry install --with dev
```

### Unit Tests (No API Token Required)

Run all unit tests:

```bash
pytest tests/ -v
```

Run specific test file:

```bash
pytest tests/test_client.py -v
```

Run with coverage:

```bash
pytest --cov=volley --cov-report=html --cov-report=term
```

View coverage report:

```bash
# HTML report
open htmlcov/index.html

# Terminal report is shown in output
```

### Integration Tests (Requires API Token)

Integration tests make real API calls and require a valid API token.

Set your API token:

```bash
export VOLLEY_API_TOKEN=your-api-token-here
```

Run integration tests:

```bash
pytest tests/test_integration.py -v
```

**Note**: Integration tests are automatically skipped if `VOLLEY_API_TOKEN` is not set.

## Writing Tests

### Unit Test Example

```python
import pytest
from unittest.mock import Mock, patch
from volley import VolleyClient, VolleyException

def test_client_initialization():
    """Test client initialization."""
    client = VolleyClient("test-token")
    assert client.api_token == "test-token"
    assert client.base_url == "https://api.volleyhooks.com"
```

### Integration Test Example

```python
import os
import pytest
from volley import VolleyClient

@pytest.mark.skipif(
    not os.getenv("VOLLEY_API_TOKEN"),
    reason="VOLLEY_API_TOKEN environment variable not set",
)
def test_list_organizations():
    """Test listing organizations."""
    api_token = os.getenv("VOLLEY_API_TOKEN")
    client = VolleyClient(api_token)
    
    orgs = client.organizations.list()
    assert isinstance(orgs, list)
```

## Test Coverage

The SDK aims for high test coverage. Current coverage targets:

- **Unit Tests**: 80%+ coverage
- **Integration Tests**: Cover all major API endpoints

View coverage report:

```bash
pytest --cov=volley --cov-report=html
open htmlcov/index.html
```

## Continuous Integration

Tests are run automatically in CI/CD pipelines. All tests must pass before merging.

## Mocking HTTP Requests

For unit tests, use `unittest.mock` to mock the `requests.Session`:

```python
from unittest.mock import Mock, patch

@patch("volley.client.requests.Session")
def test_request(mock_session_class):
    mock_session = Mock()
    mock_response = Mock()
    mock_response.ok = True
    mock_response.json.return_value = {"id": 1}
    mock_response.content = b'{"id": 1}'
    mock_session.request.return_value = mock_response
    mock_session_class.return_value = mock_session
    
    client = VolleyClient("test-token")
    result = client.request("GET", "/api/org")
    
    assert result == {"id": 1}
```

## Best Practices

1. **Use descriptive test names**: Test names should clearly describe what they test
2. **One assertion per test**: Keep tests focused on a single behavior
3. **Use fixtures**: Share common setup code using pytest fixtures
4. **Mock external dependencies**: Don't make real API calls in unit tests
5. **Test error cases**: Include tests for error handling and edge cases
6. **Keep tests fast**: Unit tests should run quickly (< 1 second total)

## Troubleshooting

### Import Errors

If you get import errors, make sure you've installed the package:

```bash
pip install -e .
```

### Missing Dependencies

Install development dependencies:

```bash
pip install -e ".[dev]"
```

### Integration Test Failures

- Verify your API token is valid
- Check that you have access to the test organization/project
- Ensure network connectivity to api.volleyhooks.com


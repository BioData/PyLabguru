# PyLabguru

A Python SDK for the Labguru API that provides easy access to laboratory management functionality.

## Installation

```bash
pip install pylabguru
```

## Quick Start

```python
from pylabguru import LabguruClient

# Initialize the client
client = LabguruClient(
    base_url="https://your-labguru-instance.com",
    email="your-email@example.com", 
    password="your-password"
)

# List antibodies
antibodies = client.antibodies.list()
print(f"Found {len(antibodies)} antibodies")

# Create a new antibody
new_antibody = client.antibodies.create({
    "item": {
        "title": "Anti-GFP Antibody",
        "description": "Green fluorescent protein antibody"
    }
})

# Get a specific antibody
antibody = client.antibodies.get(antibody_id=123)

# Update an antibody
updated = client.antibodies.update(123, {
    "item": {
        "description": "Updated description"
    }
})
```

## Available Resources

The SDK provides access to the following Labguru resources:

- **Antibodies** - `client.antibodies`
- **Experiments** - `client.experiments`  
- **Protocols** - `client.protocols`
- **Stocks** - `client.stocks`
- **Projects** - `client.projects`

Each resource supports standard CRUD operations:
- `list()` - List all resources with optional pagination
- `get(id)` - Get a specific resource by ID
- `create(data)` - Create a new resource
- `update(id, data)` - Update an existing resource
- `delete(id)` - Delete a resource

## Error Handling

The SDK provides specific exception types for different error scenarios:

```python
from pylabguru import LabguruClient, AuthenticationError, APIError, NotFoundError

try:
    client = LabguruClient(base_url, email, password)
    antibody = client.antibodies.get(999999)
except AuthenticationError:
    print("Invalid credentials")
except NotFoundError:
    print("Antibody not found")
except APIError as e:
    print(f"API error: {e}")
```

## Pagination

Many list operations support pagination:

```python
# Get first page
page1 = client.antibodies.list(page=1)

# Get results with metadata
results = client.antibodies.list(meta=True)
```

## Advanced Usage

### Custom Request Parameters

You can pass additional parameters to list operations:

```python
# Filter results (check API docs for available filters)
filtered = client.antibodies.list(name="GFP")
```

### Stocks by Barcode

The stocks resource includes a special method for barcode lookup:

```python
stock = client.stocks.get_by_barcode("ABC123")
```

## Development

To set up for development:

```bash
# Clone the repository
git clone https://github.com/biodata/pylabguru.git
cd pylabguru

# Install in development mode
pip install -e .[dev]

# Run tests
pytest

# Format code
black pylabguru/

# Type checking
mypy pylabguru/
```

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
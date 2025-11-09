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

The SDK provides complete coverage of the Labguru API with 73 resources organized into the following categories:

### Core Biological & Laboratory Resources
- **Antibodies** - `client.antibodies`
- **Bacteria** - `client.bacteria`
- **Cell Lines** - `client.cell_lines`
- **Compounds** - `client.compounds`
- **Experiments** - `client.experiments`
- **Flies** - `client.flies`
- **Fungi** - `client.fungi`
- **Genes** - `client.genes`
- **Lipids** - `client.lipids`
- **Plasmids** - `client.plasmids`
- **Plants** - `client.plants`
- **Plates** - `client.plates`
- **Primers** - `client.primers`
- **Proteins** - `client.proteins`
- **Protocols** - `client.protocols`
- **Seeds** - `client.seeds`
- **Sequences** - `client.sequences`
- **Stocks** - `client.stocks`
- **Tissues** - `client.tissues`
- **Vectors** - `client.vectors`
- **Viruses** - `client.viruses`
- **Worms** - `client.worms`
- **Yeasts** - `client.yeasts`
- **Zebrafish** - `client.zebrafish`

### Organization & Documentation
- **Attachments** - `client.attachments`
- **Comments** - `client.comments`
- **Companies** - `client.companies`
- **Datasets** - `client.datasets`
- **Documents** - `client.documents`
- **Events** - `client.events`
- **Figures** - `client.figures`
- **Flags** - `client.flags`
- **Members** - `client.members`
- **Messages** - `client.messages`
- **Milestones** - `client.milestones`
- **Notes** - `client.notes`
- **Papers** - `client.papers`
- **Projects** - `client.projects`
- **Reports** - `client.reports`
- **SOPs** - `client.sops`
- **Tags** - `client.tags`
- **Teams** - `client.teams`
- **Whiteboard Posts** - `client.whiteboard_posts`
- **Workflows** - `client.workflows`

### Laboratory Management
- **Boxes** - `client.boxes`
- **Instruments** - `client.instruments`
- **Line Items** - `client.lineitems`
- **Materials** - `client.materials`
- **Orders** - `client.orders`
- **Recipes** - `client.recipes`
- **Storages** - `client.storages`
- **Units** - `client.units`
- **Visualizations** - `client.visualizations`
- **Webhooks** - `client.webhooks`

### Maintenance System
- **Maintenances** - `client.maintenances`
- **Maintenance Events** - `client.maintenance_events`
- **Maintenance Templates** - `client.maintenance_templates`
- **Maintenance Types** - `client.maintenance_types`

### Rodent Management
- **Rodent Cages** - `client.rodent_cages`
- **Rodent Specimens** - `client.rodent_specimens`
- **Rodent Strains** - `client.rodent_strains`

### New API Features (v6.12+)
- **Collections** - `client.collections` - Custom generic collections
- **Collection Items** - `client.collection_items` - Items within collections
- **Elements** - `client.elements` - Content containers in experiments/protocols/documents/reports
- **Measurements** - `client.measurements` - Submit measurement data from equipment
- **Pool Events** - `client.pool_events` - Sample pooling actions
- **Sections** - `client.sections` - Experiment procedures (sections)
- **Shopping Lists** - `client.shopping_lists` - Shopping list management

### Standard CRUD Operations

Each resource supports standard CRUD operations:
- `list()` - List all resources with optional pagination
- `get(id)` - Get a specific resource by ID
- `create(data)` - Create a new resource
- `update(id, data)` - Update an existing resource
- `delete(id)` - Delete a resource

### Special Operations

**Stocks**
- `get_by_barcode(barcode)` - Retrieve stock by barcode

**Experiments (V2 API)**
- `list_v2()` - List experiments using stable V2 endpoint
- `copy_section(section_id, target_experiment_ids)` - Copy section to experiments

**Instruments (V2 API)**
- `list_v2()` - List instruments using stable V2 endpoint

**Reports (V2 API)**
- `copy_section(section_id, target_report_ids)` - Copy section to reports

**Elements**
- `sort(element_ids)` - Sort elements by ID order

**Sections**
- `sort(section_ids)` - Sort sections by ID order

**Measurements**
- `submit(experiment_id, data)` - Submit measurement data to experiment

**Pool Events**
- `create_pool(data)` - Create sample pooling event

**Shopping Lists**
- `add_item(data)` - Add item to shopping list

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

### Special Resource Operations

The SDK includes specialized methods for advanced operations:

```python
# Stocks by barcode
stock = client.stocks.get_by_barcode("ABC123")

# Submit measurement data from equipment
client.measurements.submit(experiment_id=123, data={
    "measurement_type": "temperature",
    "value": 37.5,
    "unit": "celsius"
})

# Copy sections between experiments (V2 API)
client.experiments.copy_section(
    section_id=456,
    target_experiment_ids=[789, 790]
)

# Sort elements within an experiment
client.elements.sort(element_ids=[1, 3, 2, 4])

# Add item to shopping list
client.shopping_lists.add_item({
    "name": "Lab supplies",
    "quantity": 10
})

# Use V2 API endpoints (stable versions)
experiments = client.experiments.list_v2(page=1)
instruments = client.instruments.list_v2()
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
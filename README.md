# Content Generator

A flexible Python utility for generating various types of content including text, passwords, UUIDs, and more.

## Features

- **Random Text Generation**: Generate lorem ipsum text, random words, and sentences
- **Secure Password Generator**: Create strong, customizable passwords
- **UUID Generation**: Generate unique identifiers in multiple formats
- **Data Generation**: Create random user data, emails, and usernames
- **Customizable**: Flexible parameters for all generation methods

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from content_generator import ContentGenerator

# Initialize the generator
gen = ContentGenerator()

# Generate random text
text = gen.generate_text(paragraphs=3)

# Generate a secure password
password = gen.generate_password(length=16, include_symbols=True)

# Generate a UUID
uuid = gen.generate_uuid()

# Generate random user data
user = gen.generate_user_data()
```

## Usage Examples

### Text Generation

```python
# Generate lorem ipsum paragraphs
text = gen.generate_text(paragraphs=5, lorem_ipsum=True)

# Generate random sentences
sentences = gen.generate_sentences(count=10)

# Generate random words
words = gen.generate_words(count=50)
```

### Password Generation

```python
# Basic password
password = gen.generate_password(length=12)

# Complex password with all character types
password = gen.generate_password(
    length=20,
    include_uppercase=True,
    include_lowercase=True,
    include_numbers=True,
    include_symbols=True
)

# Multiple passwords
passwords = gen.generate_passwords(count=10, length=16)
```

### UUID and Identifier Generation

```python
# UUID v4
uuid = gen.generate_uuid()

# UUID v1
uuid = gen.generate_uuid(version=1)

# Short alphanumeric ID
short_id = gen.generate_short_id(length=8)
```

### Data Generation

```python
# Random user data
user = gen.generate_user_data()
# Returns: {'username': 'user_abc123', 'email': 'user_abc123@example.com', 'id': '...'}

# Random email
email = gen.generate_email(domain='mycompany.com')

# Random username
username = gen.generate_username()
```

## API Reference

### ContentGenerator

Main class for content generation.

#### Methods

- `generate_text(paragraphs=1, lorem_ipsum=False)` - Generate random text
- `generate_sentences(count=5)` - Generate random sentences
- `generate_words(count=10)` - Generate random words
- `generate_password(length=12, **options)` - Generate secure password
- `generate_passwords(count=5, length=12, **options)` - Generate multiple passwords
- `generate_uuid(version=4)` - Generate UUID
- `generate_short_id(length=8)` - Generate short alphanumeric ID
- `generate_user_data()` - Generate random user data
- `generate_email(domain='example.com')` - Generate random email
- `generate_username()` - Generate random username

## Testing

Run the test suite:

```bash
python -m pytest test_content_generator.py -v
```

## Requirements

- Python 3.7+
- No external dependencies for core functionality

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

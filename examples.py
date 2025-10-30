"""
Examples demonstrating various uses of the ContentGenerator.

Run this file to see different generation capabilities in action.
"""

from content_generator import ContentGenerator


def example_text_generation():
    """Demonstrate text generation features."""
    print("=" * 60)
    print("TEXT GENERATION EXAMPLES")
    print("=" * 60)

    gen = ContentGenerator()

    print("\n1. Lorem Ipsum Text (2 paragraphs):")
    print("-" * 60)
    print(gen.generate_text(paragraphs=2, lorem_ipsum=True))

    print("\n2. Random Sentences (5 sentences):")
    print("-" * 60)
    sentences = gen.generate_sentences(count=5)
    for i, sentence in enumerate(sentences, 1):
        print(f"{i}. {sentence}")

    print("\n3. Random Words (20 words):")
    print("-" * 60)
    words = gen.generate_words(count=20)
    print(", ".join(words))

    print("\n4. Random Text Paragraphs (3 paragraphs):")
    print("-" * 60)
    print(gen.generate_text(paragraphs=3))


def example_password_generation():
    """Demonstrate password generation features."""
    print("\n\n" + "=" * 60)
    print("PASSWORD GENERATION EXAMPLES")
    print("=" * 60)

    gen = ContentGenerator()

    print("\n1. Simple Passwords (12 characters):")
    print("-" * 60)
    for pwd in gen.generate_passwords(count=5, length=12):
        print(f"   {pwd}")

    print("\n2. Complex Passwords with Symbols (16 characters):")
    print("-" * 60)
    for pwd in gen.generate_passwords(
        count=5,
        length=16,
        include_uppercase=True,
        include_lowercase=True,
        include_numbers=True,
        include_symbols=True
    ):
        print(f"   {pwd}")

    print("\n3. Numeric-Only Passwords (8 digits):")
    print("-" * 60)
    for pwd in gen.generate_passwords(
        count=5,
        length=8,
        include_uppercase=False,
        include_lowercase=False,
        include_numbers=True,
        include_symbols=False
    ):
        print(f"   {pwd}")


def example_uuid_generation():
    """Demonstrate UUID and ID generation features."""
    print("\n\n" + "=" * 60)
    print("UUID AND ID GENERATION EXAMPLES")
    print("=" * 60)

    gen = ContentGenerator()

    print("\n1. UUID v4 (Random UUIDs):")
    print("-" * 60)
    for _ in range(5):
        print(f"   {gen.generate_uuid(version=4)}")

    print("\n2. UUID v1 (Time-based UUIDs):")
    print("-" * 60)
    for _ in range(5):
        print(f"   {gen.generate_uuid(version=1)}")

    print("\n3. Short Alphanumeric IDs (8 characters):")
    print("-" * 60)
    for _ in range(10):
        print(f"   {gen.generate_short_id(length=8)}")


def example_data_generation():
    """Demonstrate user data generation features."""
    print("\n\n" + "=" * 60)
    print("DATA GENERATION EXAMPLES")
    print("=" * 60)

    gen = ContentGenerator()

    print("\n1. Random Usernames:")
    print("-" * 60)
    for _ in range(10):
        print(f"   {gen.generate_username()}")

    print("\n2. Random Email Addresses:")
    print("-" * 60)
    for _ in range(10):
        print(f"   {gen.generate_email()}")

    print("\n3. Custom Domain Emails:")
    print("-" * 60)
    domains = ['company.com', 'startup.io', 'tech.dev', 'myapp.com']
    for domain in domains:
        for _ in range(2):
            print(f"   {gen.generate_email(domain=domain)}")

    print("\n4. Complete User Data:")
    print("-" * 60)
    for i in range(5):
        user = gen.generate_user_data()
        print(f"\nUser {i + 1}:")
        print(f"   Username: {user['username']}")
        print(f"   Email:    {user['email']}")
        print(f"   ID:       {user['id']}")


def example_color_and_numbers():
    """Demonstrate color and number generation features."""
    print("\n\n" + "=" * 60)
    print("COLOR AND NUMBER GENERATION EXAMPLES")
    print("=" * 60)

    gen = ContentGenerator()

    print("\n1. Hex Color Codes:")
    print("-" * 60)
    colors = [gen.generate_hex_color() for _ in range(15)]
    for i in range(0, len(colors), 5):
        print("   " + "  ".join(colors[i:i+5]))

    print("\n2. Random Number Sequences:")
    print("-" * 60)
    print("   Small numbers (1-10):")
    print(f"   {gen.generate_number_sequence(count=15, min_val=1, max_val=10)}")

    print("\n   Large numbers (100-1000):")
    print(f"   {gen.generate_number_sequence(count=15, min_val=100, max_val=1000)}")


def example_reproducible_generation():
    """Demonstrate reproducible generation with seed."""
    print("\n\n" + "=" * 60)
    print("REPRODUCIBLE GENERATION (with seed)")
    print("=" * 60)

    print("\n1. First generation with seed=42:")
    print("-" * 60)
    gen1 = ContentGenerator(seed=42)
    print("Usernames:", [gen1.generate_username() for _ in range(5)])
    print("Colors:", [gen1.generate_hex_color() for _ in range(5)])

    print("\n2. Second generation with seed=42 (should match):")
    print("-" * 60)
    gen2 = ContentGenerator(seed=42)
    print("Usernames:", [gen2.generate_username() for _ in range(5)])
    print("Colors:", [gen2.generate_hex_color() for _ in range(5)])


def main():
    """Run all examples."""
    example_text_generation()
    example_password_generation()
    example_uuid_generation()
    example_data_generation()
    example_color_and_numbers()
    example_reproducible_generation()

    print("\n\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == '__main__':
    main()

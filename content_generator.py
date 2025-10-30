"""
Content Generator - A flexible utility for generating various types of content.

This module provides tools for generating random text, passwords, UUIDs, and user data.
"""

import random
import string
import uuid
import secrets
from typing import List, Dict


class ContentGenerator:
    """Main class for generating various types of content."""

    # Lorem ipsum text for placeholder generation
    LOREM_IPSUM = """Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
    tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud
    exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor
    in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur
    sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est
    laborum."""

    # Sample word lists for random text generation
    ADJECTIVES = [
        'quick', 'lazy', 'sleepy', 'noisy', 'hungry', 'brave', 'calm', 'eager',
        'gentle', 'happy', 'jolly', 'kind', 'lively', 'nice', 'proud', 'silly',
        'witty', 'zealous', 'bright', 'clever', 'daring', 'fancy', 'gleaming'
    ]

    NOUNS = [
        'fox', 'dog', 'cat', 'bird', 'lion', 'tiger', 'bear', 'elephant',
        'rabbit', 'mouse', 'horse', 'cow', 'sheep', 'goat', 'pig', 'duck',
        'chicken', 'fish', 'whale', 'dolphin', 'eagle', 'hawk', 'owl'
    ]

    VERBS = [
        'jumps', 'runs', 'walks', 'sleeps', 'eats', 'drinks', 'plays', 'works',
        'studies', 'reads', 'writes', 'sings', 'dances', 'flies', 'swims', 'climbs'
    ]

    def __init__(self, seed: int = None):
        """
        Initialize the ContentGenerator.

        Args:
            seed: Optional random seed for reproducible results
        """
        if seed is not None:
            random.seed(seed)

    def generate_text(self, paragraphs: int = 1, lorem_ipsum: bool = False) -> str:
        """
        Generate random text.

        Args:
            paragraphs: Number of paragraphs to generate
            lorem_ipsum: If True, use lorem ipsum text

        Returns:
            Generated text as a string
        """
        if lorem_ipsum:
            return '\n\n'.join([self.LOREM_IPSUM for _ in range(paragraphs)])

        result = []
        for _ in range(paragraphs):
            sentences = self.generate_sentences(random.randint(3, 7))
            result.append(' '.join(sentences))

        return '\n\n'.join(result)

    def generate_sentences(self, count: int = 5) -> List[str]:
        """
        Generate random sentences.

        Args:
            count: Number of sentences to generate

        Returns:
            List of generated sentences
        """
        sentences = []
        for _ in range(count):
            sentence_type = random.randint(1, 3)

            if sentence_type == 1:
                # Simple: "The [adjective] [noun] [verb]."
                sentence = f"The {random.choice(self.ADJECTIVES)} {random.choice(self.NOUNS)} {random.choice(self.VERBS)}."
            elif sentence_type == 2:
                # Compound: "The [adjective] [noun] [verb] and [verb]."
                sentence = f"The {random.choice(self.ADJECTIVES)} {random.choice(self.NOUNS)} {random.choice(self.VERBS)} and {random.choice(self.VERBS)}."
            else:
                # Complex: "The [adjective] [noun] [verb] while the [adjective] [noun] [verb]."
                sentence = f"The {random.choice(self.ADJECTIVES)} {random.choice(self.NOUNS)} {random.choice(self.VERBS)} while the {random.choice(self.ADJECTIVES)} {random.choice(self.NOUNS)} {random.choice(self.VERBS)}."

            sentences.append(sentence.capitalize())

        return sentences

    def generate_words(self, count: int = 10) -> List[str]:
        """
        Generate random words.

        Args:
            count: Number of words to generate

        Returns:
            List of random words
        """
        word_pool = self.ADJECTIVES + self.NOUNS + self.VERBS
        return random.choices(word_pool, k=count)

    def generate_password(self,
                         length: int = 12,
                         include_uppercase: bool = True,
                         include_lowercase: bool = True,
                         include_numbers: bool = True,
                         include_symbols: bool = False) -> str:
        """
        Generate a secure random password.

        Args:
            length: Length of the password
            include_uppercase: Include uppercase letters
            include_lowercase: Include lowercase letters
            include_numbers: Include numbers
            include_symbols: Include special symbols

        Returns:
            Generated password as a string
        """
        if length < 1:
            raise ValueError("Password length must be at least 1")

        # Build character pool
        chars = ''
        if include_lowercase:
            chars += string.ascii_lowercase
        if include_uppercase:
            chars += string.ascii_uppercase
        if include_numbers:
            chars += string.digits
        if include_symbols:
            chars += string.punctuation

        if not chars:
            raise ValueError("At least one character type must be included")

        # Use secrets for cryptographically strong random password
        password = ''.join(secrets.choice(chars) for _ in range(length))

        return password

    def generate_passwords(self, count: int = 5, length: int = 12, **kwargs) -> List[str]:
        """
        Generate multiple passwords.

        Args:
            count: Number of passwords to generate
            length: Length of each password
            **kwargs: Additional arguments passed to generate_password

        Returns:
            List of generated passwords
        """
        return [self.generate_password(length=length, **kwargs) for _ in range(count)]

    def generate_uuid(self, version: int = 4) -> str:
        """
        Generate a UUID.

        Args:
            version: UUID version (1 or 4)

        Returns:
            UUID as a string
        """
        if version == 1:
            return str(uuid.uuid1())
        elif version == 4:
            return str(uuid.uuid4())
        else:
            raise ValueError("Only UUID versions 1 and 4 are supported")

    def generate_short_id(self, length: int = 8) -> str:
        """
        Generate a short alphanumeric ID.

        Args:
            length: Length of the ID

        Returns:
            Short ID as a string
        """
        chars = string.ascii_letters + string.digits
        return ''.join(random.choices(chars, k=length))

    def generate_username(self) -> str:
        """
        Generate a random username.

        Returns:
            Generated username
        """
        adjective = random.choice(self.ADJECTIVES)
        noun = random.choice(self.NOUNS)
        number = random.randint(10, 999)

        patterns = [
            f"{adjective}_{noun}{number}",
            f"{noun}{number}",
            f"{adjective}{noun}",
            f"user_{adjective}{number}"
        ]

        return random.choice(patterns)

    def generate_email(self, domain: str = 'example.com') -> str:
        """
        Generate a random email address.

        Args:
            domain: Email domain

        Returns:
            Generated email address
        """
        username = self.generate_username()
        return f"{username}@{domain}"

    def generate_user_data(self) -> Dict[str, str]:
        """
        Generate random user data.

        Returns:
            Dictionary containing username, email, and ID
        """
        username = self.generate_username()
        return {
            'username': username,
            'email': f"{username}@example.com",
            'id': self.generate_uuid()
        }

    def generate_hex_color(self) -> str:
        """
        Generate a random hex color code.

        Returns:
            Hex color code as a string (e.g., '#A3F2B4')
        """
        return f"#{random.randint(0, 0xFFFFFF):06x}".upper()

    def generate_number_sequence(self, count: int = 10, min_val: int = 1, max_val: int = 100) -> List[int]:
        """
        Generate a sequence of random numbers.

        Args:
            count: Number of values to generate
            min_val: Minimum value (inclusive)
            max_val: Maximum value (inclusive)

        Returns:
            List of random integers
        """
        return [random.randint(min_val, max_val) for _ in range(count)]


def main():
    """Example usage of ContentGenerator."""
    gen = ContentGenerator()

    print("=== Content Generator Demo ===\n")

    print("1. Random Text:")
    print(gen.generate_text(paragraphs=2))
    print()

    print("2. Secure Passwords:")
    passwords = gen.generate_passwords(count=3, length=16, include_symbols=True)
    for pwd in passwords:
        print(f"   {pwd}")
    print()

    print("3. UUIDs:")
    for _ in range(3):
        print(f"   {gen.generate_uuid()}")
    print()

    print("4. User Data:")
    for _ in range(3):
        user = gen.generate_user_data()
        print(f"   {user}")
    print()

    print("5. Hex Colors:")
    colors = [gen.generate_hex_color() for _ in range(5)]
    print(f"   {', '.join(colors)}")
    print()


if __name__ == '__main__':
    main()

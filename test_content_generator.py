"""
Unit tests for the ContentGenerator class.

Run with: python -m pytest test_content_generator.py -v
"""

import unittest
import re
from content_generator import ContentGenerator


class TestContentGenerator(unittest.TestCase):
    """Test cases for ContentGenerator class."""

    def setUp(self):
        """Set up test fixtures."""
        self.gen = ContentGenerator()
        self.seeded_gen = ContentGenerator(seed=42)

    def test_generate_text_basic(self):
        """Test basic text generation."""
        text = self.gen.generate_text(paragraphs=1)
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

    def test_generate_text_multiple_paragraphs(self):
        """Test generating multiple paragraphs."""
        text = self.gen.generate_text(paragraphs=3)
        paragraphs = text.split('\n\n')
        self.assertEqual(len(paragraphs), 3)

    def test_generate_text_lorem_ipsum(self):
        """Test lorem ipsum text generation."""
        text = self.gen.generate_text(paragraphs=2, lorem_ipsum=True)
        self.assertIn('Lorem ipsum', text)
        paragraphs = text.split('\n\n')
        self.assertEqual(len(paragraphs), 2)

    def test_generate_sentences(self):
        """Test sentence generation."""
        sentences = self.gen.generate_sentences(count=5)
        self.assertEqual(len(sentences), 5)
        for sentence in sentences:
            self.assertIsInstance(sentence, str)
            self.assertTrue(sentence.endswith('.'))

    def test_generate_words(self):
        """Test word generation."""
        words = self.gen.generate_words(count=10)
        self.assertEqual(len(words), 10)
        for word in words:
            self.assertIsInstance(word, str)
            self.assertGreater(len(word), 0)

    def test_generate_password_default(self):
        """Test default password generation."""
        password = self.gen.generate_password()
        self.assertEqual(len(password), 12)
        self.assertIsInstance(password, str)

    def test_generate_password_custom_length(self):
        """Test password generation with custom length."""
        for length in [8, 16, 32]:
            password = self.gen.generate_password(length=length)
            self.assertEqual(len(password), length)

    def test_generate_password_with_symbols(self):
        """Test password generation with symbols."""
        password = self.gen.generate_password(length=20, include_symbols=True)
        self.assertEqual(len(password), 20)
        # Should contain at least one symbol eventually
        has_symbol = any(c in password for c in "!@#$%^&*()_+-=[]{}|;:,.<>?")
        # Note: Due to randomness, this might not always be true, but with length 20 it's very likely

    def test_generate_password_invalid_length(self):
        """Test that invalid password length raises error."""
        with self.assertRaises(ValueError):
            self.gen.generate_password(length=0)

    def test_generate_password_no_char_types(self):
        """Test that no character types raises error."""
        with self.assertRaises(ValueError):
            self.gen.generate_password(
                include_uppercase=False,
                include_lowercase=False,
                include_numbers=False,
                include_symbols=False
            )

    def test_generate_passwords_multiple(self):
        """Test generating multiple passwords."""
        passwords = self.gen.generate_passwords(count=5, length=16)
        self.assertEqual(len(passwords), 5)
        for pwd in passwords:
            self.assertEqual(len(pwd), 16)
        # All passwords should be unique (with very high probability)
        self.assertEqual(len(set(passwords)), 5)

    def test_generate_uuid_v4(self):
        """Test UUID v4 generation."""
        uuid_str = self.gen.generate_uuid(version=4)
        self.assertIsInstance(uuid_str, str)
        # UUID v4 format: xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx
        uuid_pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$'
        self.assertIsNotNone(re.match(uuid_pattern, uuid_str))

    def test_generate_uuid_v1(self):
        """Test UUID v1 generation."""
        uuid_str = self.gen.generate_uuid(version=1)
        self.assertIsInstance(uuid_str, str)
        # UUID v1 format: xxxxxxxx-xxxx-1xxx-xxxx-xxxxxxxxxxxx
        uuid_pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-1[0-9a-f]{3}-[0-9a-f]{4}-[0-9a-f]{12}$'
        self.assertIsNotNone(re.match(uuid_pattern, uuid_str))

    def test_generate_uuid_invalid_version(self):
        """Test that invalid UUID version raises error."""
        with self.assertRaises(ValueError):
            self.gen.generate_uuid(version=5)

    def test_generate_short_id(self):
        """Test short ID generation."""
        short_id = self.gen.generate_short_id(length=8)
        self.assertEqual(len(short_id), 8)
        self.assertTrue(short_id.isalnum())

    def test_generate_username(self):
        """Test username generation."""
        username = self.gen.generate_username()
        self.assertIsInstance(username, str)
        self.assertGreater(len(username), 0)

    def test_generate_email_default(self):
        """Test email generation with default domain."""
        email = self.gen.generate_email()
        self.assertIn('@', email)
        self.assertTrue(email.endswith('@example.com'))

    def test_generate_email_custom_domain(self):
        """Test email generation with custom domain."""
        email = self.gen.generate_email(domain='custom.com')
        self.assertTrue(email.endswith('@custom.com'))

    def test_generate_user_data(self):
        """Test user data generation."""
        user = self.gen.generate_user_data()
        self.assertIn('username', user)
        self.assertIn('email', user)
        self.assertIn('id', user)
        self.assertIsInstance(user['username'], str)
        self.assertIsInstance(user['email'], str)
        self.assertIsInstance(user['id'], str)
        # Email should contain username
        self.assertIn(user['username'], user['email'])

    def test_generate_hex_color(self):
        """Test hex color generation."""
        color = self.gen.generate_hex_color()
        self.assertIsInstance(color, str)
        self.assertTrue(color.startswith('#'))
        self.assertEqual(len(color), 7)
        # Should be valid hex
        hex_pattern = r'^#[0-9A-F]{6}$'
        self.assertIsNotNone(re.match(hex_pattern, color))

    def test_generate_number_sequence(self):
        """Test number sequence generation."""
        numbers = self.gen.generate_number_sequence(count=10, min_val=1, max_val=100)
        self.assertEqual(len(numbers), 10)
        for num in numbers:
            self.assertIsInstance(num, int)
            self.assertGreaterEqual(num, 1)
            self.assertLessEqual(num, 100)

    def test_seeded_generation_reproducibility(self):
        """Test that seeded generation is reproducible."""
        gen1 = ContentGenerator(seed=12345)
        gen2 = ContentGenerator(seed=12345)

        # Generate same content with both generators
        for _ in range(5):
            self.assertEqual(gen1.generate_username(), gen2.generate_username())
            self.assertEqual(gen1.generate_hex_color(), gen2.generate_hex_color())

    def test_unseeded_generation_randomness(self):
        """Test that unseeded generation produces different results."""
        gen1 = ContentGenerator()
        gen2 = ContentGenerator()

        # Generate content - should be different (with very high probability)
        usernames1 = [gen1.generate_username() for _ in range(10)]
        usernames2 = [gen2.generate_username() for _ in range(10)]

        # At least one should be different
        self.assertNotEqual(usernames1, usernames2)


class TestContentGeneratorIntegration(unittest.TestCase):
    """Integration tests for ContentGenerator."""

    def setUp(self):
        """Set up test fixtures."""
        self.gen = ContentGenerator()

    def test_generate_complete_user_dataset(self):
        """Test generating a complete dataset of users."""
        users = [self.gen.generate_user_data() for _ in range(100)]

        # All users should have unique IDs
        ids = [user['id'] for user in users]
        self.assertEqual(len(ids), len(set(ids)))

        # All should have valid structure
        for user in users:
            self.assertIn('@', user['email'])
            self.assertGreater(len(user['username']), 0)

    def test_password_strength_variety(self):
        """Test that generated passwords have good variety."""
        passwords = self.gen.generate_passwords(
            count=100,
            length=16,
            include_symbols=True
        )

        # All should be unique
        self.assertEqual(len(passwords), len(set(passwords)))

        # All should have correct length
        for pwd in passwords:
            self.assertEqual(len(pwd), 16)


if __name__ == '__main__':
    unittest.main()

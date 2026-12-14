#!/usr/bin/env python3
"""Tests for the oversleeping excuse generator."""

import os
import tempfile
import unittest
from unittest.mock import patch

import main


class TestEntry(unittest.TestCase):
    """Test suite for excuse generation."""
    
    def test_generate_excuse_returns_string(self):
        """Test that generate_excuse returns a string."""
        result = main.generate_excuse()
        self.assertIsInstance(result, str)
    
    def test_generate_excuse_not_empty(self):
        """Test that the excuse is not empty."""
        result = main.generate_excuse()
        self.assertTrue(len(result) > 0)
    
    def test_generate_excuse_under_200_chars(self):
        """Test that the excuse is under 200 characters."""
        result = main.generate_excuse()
        self.assertLess(len(result), 200)
    
    def test_generate_excuse_deterministic(self):
        """Test that generate_excuse returns the same result each time."""
        result1 = main.generate_excuse()
        result2 = main.generate_excuse()
        self.assertEqual(result1, result2)
    
    def test_generate_excuse_specific_content(self):
        """Test that the excuse is the expected winner."""
        result = main.generate_excuse()
        self.assertEqual(
            result,
            "My skeleton left for work at 6:40 without me, so I spent an hour "
            "wrestling it back into bed while my pillow took notes"
        )
    
    def test_main_creates_output_file(self):
        """Test that main() creates the output file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "entry.txt")
            
            # Patch the output directory
            with patch("main.os.path.join", return_value=output_path):
                with patch("main.os.makedirs"):
                    result = main.main()
            
            # Check the file was created with correct content
            self.assertTrue(os.path.exists(output_path))
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, result)
    
    def test_main_returns_excuse(self):
        """Test that main() returns the excuse."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "entry.txt")
            with patch("main.os.makedirs"):
                with patch("main.os.path.join", return_value=output_path):
                    result = main.main()
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
    
    def test_output_is_single_line(self):
        """Test that the output is a single line (no newlines in content)."""
        result = main.generate_excuse()
        self.assertNotIn("\n", result)
        self.assertNotIn("\r", result)
    
    def test_excuse_is_funny_specific(self):
        """Test that excuse contains specific, visual elements (not generic alarm joke)."""
        result = main.generate_excuse()
        # Should not be generic alarm/snooze joke
        generic_terms = ["alarm", "snooze button", "clock"]
        for term in generic_terms:
            self.assertNotIn(term.lower(), result.lower())
        # Should contain specific, visual/visceral detail
        self.assertTrue(len(result.split()) >= 10)  # Specific requires detail
    
    def test_no_external_dependencies(self):
        """Test that main.py uses only stdlib."""
        import main as main_module
        import sys
        
        # Get all imported modules
        main_imports = set()
        for name, val in vars(main_module).items():
            if hasattr(val, "__module__"):
                module = val.__module__
                if module:
                    root_module = module.split(".")[0]
                    main_imports.add(root_module)
        
        # Allow only stdlib and builtins
        stdlib_modules = {
            "builtins", "hashlib", "os", "sys", "random", 
            "json", "math", "datetime", "collections", "itertools",
            "__main__", "main"
        }
        
        for module in main_imports:
            if module not in stdlib_modules and not module.startswith("_"):
                # Check if it's a stdlib module
                try:
                    mod = sys.modules.get(module)
                    if mod and hasattr(mod, "__file__") and mod.__file__:
                        # Third-party modules usually in site-packages
                        self.assertNotIn("site-packages", mod.__file__)
                except:
                    pass


if __name__ == "__main__":
    unittest.main()

# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import unittest
import tempfile
import json
import os
from research_generator.readers import read_repo_code, read_project_notes, read_jupyter_notebook
from research_generator.models import generate_section

class TestResearchPipeline(unittest.TestCase):
    def test_read_files(self):
        # Using a small directory for testing
        repo_data = read_repo_code("git-dev-concierge/research_agent_core/tests")
        self.assertGreater(len(repo_data), 0)
        
    def test_generate_section(self):
        # This will test if the model call works
        # Note: Might fail due to rate limits/quota, but verifies import and setup
        try:
            data = "Test project context: This is a test."
            section = generate_section(data, "Introduction")
            self.assertIsInstance(section, str)
            self.assertGreater(len(section), 0)
            print(f"Generated section: {section[:50]}...")
        except Exception as e:
            if "RESOURCE_EXHAUSTED" in str(e):
                self.skipTest("Skipping due to rate limit/quota limit.")
            else:
                raise e

    def test_read_jupyter_notebook(self):
        # Create a mock notebook
        mock_notebook = {
            "cells": [
                {
                    "cell_type": "markdown",
                    "source": ["# Test Title\n", "This is a test notebook."]
                },
                {
                    "cell_type": "code",
                    "source": ["print('Hello World!')"]
                }
            ],
            "metadata": {}
        }
        
        with tempfile.NamedTemporaryFile(suffix=".ipynb", mode="w", delete=False) as f:
            json.dump(mock_notebook, f)
            temp_path = f.name
            
        try:
            # Read notebook using our tool
            content_str = read_jupyter_notebook(temp_path)
            content_json = json.loads(content_str)
            
            self.assertIn("cells", content_json)
            self.assertEqual(len(content_json["cells"]), 2)
            self.assertEqual(content_json["cells"][0]["cell_type"], "markdown")
            self.assertEqual(content_json["cells"][1]["cell_type"], "code")
        finally:
            # Cleanup
            if os.path.exists(temp_path):
                os.remove(temp_path)

if __name__ == "__main__":
    unittest.main()

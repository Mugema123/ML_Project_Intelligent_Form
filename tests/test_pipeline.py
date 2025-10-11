import unittest
from main import IntelligentFormAgent

class TestFormAgent(unittest.TestCase):
    def setUp(self):
        self.agent = IntelligentFormAgent()
        self.sample_file = "data/1.png"

    def test_qa_agent(self):
        response = self.agent.process_documents("Who is the requesting provider?", [self.sample_file])
        self.assertIn("Sandra", response)

    def test_summary_agent(self):
        response = self.agent.process_documents("Summarize this form", [self.sample_file])
        self.assertTrue(len(response) > 30)

    def test_analysis_agent(self):
        response = self.agent.process_documents(
            "Compare procedures across forms", [self.sample_file, self.sample_file]
        )
        self.assertIn("compare", response.lower())

if __name__ == "__main__":
    unittest.main()

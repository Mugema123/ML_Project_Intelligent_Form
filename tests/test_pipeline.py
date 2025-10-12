import unittest
from main import IntelligentFormAgent

class TestFormAgent(unittest.TestCase):
    def setUp(self):
        self.agent = IntelligentFormAgent()
        self.sample_file = "data/form1.pdf"

    def test_qa_agent(self):
        response = self.agent.process_documents("What is the patient's name?", [self.sample_file])
        self.assertIn("James Cooper", response)

    def test_summary_agent(self):
        response = self.agent.process_documents("Summarize this form", [self.sample_file])
        self.assertTrue(len(response) > 30)

if __name__ == "__main__":
    unittest.main()

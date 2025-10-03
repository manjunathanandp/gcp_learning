import unittest
from pipelines.main import run_pipeline

class TestMain(unittest.TestCase):

    def test_run_pipeline(self):
        result = run_pipeline()
        self.assertIsNotNone(result)
        self.assertEqual(result.status, 'SUCCESS')

if __name__ == '__main__':
    unittest.main()
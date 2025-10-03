import unittest
from apache_beam import Pipeline
from apache_beam.options.pipeline_options import PipelineOptions
from pipelines.src.pipelines.main import run_pipeline

class TestEndToEndPipeline(unittest.TestCase):

    def setUp(self):
        self.pipeline_options = PipelineOptions(flags=[])

    def test_pipeline_execution(self):
        with Pipeline(options=self.pipeline_options) as p:
            result = run_pipeline(p)
            self.assertIsNotNone(result)
            self.assertGreater(len(result), 0)  # Assuming the result should not be empty

if __name__ == '__main__':
    unittest.main()
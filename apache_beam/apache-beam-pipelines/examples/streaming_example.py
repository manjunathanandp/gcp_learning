from apache_beam import Pipeline
from apache_beam.options.pipeline_options import PipelineOptions
from apache_beam import io
from apache_beam import transforms

class StreamingExample:
    def __init__(self):
        self.options = PipelineOptions()
        self.pipeline = Pipeline(options=self.options)

    def run(self):
        (self.pipeline
         | 'ReadFromPubSub' >> io.ReadFromPubSub(subscription='projects/YOUR_PROJECT/subscriptions/YOUR_SUBSCRIPTION')
         | 'TransformData' >> transforms.Map(self.transform_function)
         | 'WriteToBigQuery' >> io.WriteToBigQuery(table='YOUR_PROJECT:YOUR_DATASET.YOUR_TABLE')
        )

        self.pipeline.run()

    def transform_function(self, element):
        # Implement your transformation logic here
        return element

if __name__ == '__main__':
    example = StreamingExample()
    example.run()
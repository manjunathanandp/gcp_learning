import apache_beam as beam
from apache_beam.io.kafka import WriteToKafka
from apache_beam.options.pipeline_options import PipelineOptions

bootstrap_servers = 'kafka:9092'
topic = 'my-op-topic'

pipeline_options = PipelineOptions()

with beam.Pipeline(options=pipeline_options) as p:
    (
        p
        | 'CreateTuples' >> beam.Create([
            (b'', b'Hello from Beam'),
            (b'', b'This is a test'),
            (b'', b'Kafka + Beam works!')
        ])
        | 'WriteToKafka' >> WriteToKafka(
            producer_config={'bootstrap.servers': bootstrap_servers},
            topic=topic
        )
    )
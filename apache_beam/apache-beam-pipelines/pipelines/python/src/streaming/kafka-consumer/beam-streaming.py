import argparse
import logging
import apache_beam as beam
from apache_beam.io.kafka import ReadFromKafka, WriteToKafka
from apache_beam.options.pipeline_options import PipelineOptions, StandardOptions

def run(argv=None):
    """Main entry point for the pipeline."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--bootstrap_servers',
        dest='bootstrap_servers',
        required=True,
        help='Kafka bootstrap servers (e.g., localhost:9092).'
    )
    parser.add_argument(
        '--input_topic',
        dest='input_topic',
        required=True,
        help='Kafka topic to read from.'
    )
    parser.add_argument(
        '--output_topic',
        dest='output_topic',
        required=True,
        help='Kafka topic to write to.'
    )
    
    # You might want to pass these from the command line
    # --runner=FlinkRunner --streaming --bootstrap_servers=localhost:9092 ...
    options, pipeline_args = parser.parse_known_args(argv)
    
    pipeline_options = PipelineOptions(pipeline_args)
    pipeline_options.view_as(StandardOptions).streaming = True

    with beam.Pipeline(options=pipeline_options) as p:
    # Read messages from Kafka
        lines = (
            p
            | 'ReadFromKafka' >> ReadFromKafka(
                consumer_config={'bootstrap.servers': options.bootstrap_servers},
                topics=[options.input_topic]
            )
            | 'Decode' >> beam.Map(lambda kv: kv[1].decode('utf-8'))
        )

    # Convert to key-value pairs (key can be None or derived)
    key_value_pairs = (
        lines
        | 'ToKeyValue' >> beam.Map(lambda value: (None, value.encode('utf-8')))
    )

    # Write to Kafka
    _ = (
        key_value_pairs
        | 'WriteToKafka' >> WriteToKafka(
            producer_config={'bootstrap.servers': options.bootstrap_servers},
            topic=options.output_topic
        )
    )


if __name__ == '__main__':
    logging.getLogger().setLevel(logging.INFO)
    run()

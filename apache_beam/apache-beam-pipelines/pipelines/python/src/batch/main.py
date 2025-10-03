# Apache Beam Pipeline Entry Point
import os
import csv
import apache_beam as beam
from apache_beam.transforms.sql import SqlTransform
from transforms import *
from io import StringIO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "../../../../data/samples/sample-data.csv")
RESULT_PATH = os.path.join(BASE_DIR, "../../../../data/output/result.txt")

def run_pipeline():
    with beam.Pipeline() as pipeline:
        (
            pipeline
            | 'ReadFromSource' >> beam.io.ReadFromText(DATA_PATH)
            | 'TransformData' >> custom_transform()
            | 'WriteToSink' >> beam.io.WriteToText(RESULT_PATH)
        )

def parse_csv(line):
    reader = csv.DictReader(StringIO(line), fieldnames=["name", "age", "city"])
    return next(reader)


def run_filtered_pipeline():
    conditions = {"age": 30} 
    with beam.Pipeline() as p:
        ( 
            p
            | 'ReadFromSource' >> beam.io.ReadFromText(DATA_PATH, skip_header_lines=1) 
            | 'ParseCSV' >> beam.Map(parse_csv)
            | 'FilterData' >> beam.Filter(lambda record: int(record["age"]) > 30)
            | 'WriteToSink' >> beam.io.WriteToText(RESULT_PATH)
        )        

if __name__ == '__main__':
    run_filtered_pipeline()
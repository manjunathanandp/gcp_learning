#!/bin/bash

# This script is used to run the Apache Beam pipeline.

# Activate the Python virtual environment if needed
# source venv/bin/activate

# Run the Python pipeline
python pipelines/python/src/pipelines/main.py

# Uncomment the following line to run the Java pipeline if needed
# mvn -f pipelines/java/pom.xml clean package exec:java -Dexec.mainClass="com.example.pipeline.MyPipeline"
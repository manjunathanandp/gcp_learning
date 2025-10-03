#!/bin/bash

# This script builds the release version of the Apache Beam pipelines project.

# Set the version number
VERSION="1.0.0"

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf dist/*
rm -rf build/*

# Build Python package
echo "Building Python package..."
cd pipelines/python
python setup.py sdist bdist_wheel

# Move built packages to dist folder
mv dist/* ../../dist/

# Build Java package
echo "Building Java package..."
cd ../java
mvn clean package

# Move built Java artifacts to dist folder
mv target/*.jar ../../dist/

# Tag the release
echo "Tagging the release..."
git tag -a "v$VERSION" -m "Release version $VERSION"
git push origin "v$VERSION"

echo "Release build completed successfully."
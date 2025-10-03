import apache_beam as beam

# Example transformation: Convert each line to uppercase
def custom_transform():
    return beam.Map(lambda x: x.upper())

# Example transformation: Filter data based on a condition
def filter_data(condition):
    return beam.Filter(condition)

# Example transformation: Apply a transformation function to each item
def map_data(transformation_function):
    return beam.Map(transformation_function)

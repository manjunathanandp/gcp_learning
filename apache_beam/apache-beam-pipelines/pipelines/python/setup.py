from setuptools import setup, find_packages

setup(
    name='apache-beam-pipelines',
    version='0.1.0',
    description='Apache Beam Pipelines for data processing',
    author='Your Name',
    author_email='your.email@example.com',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'apache-beam[gcp]',  # Add other dependencies as needed
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: Apache Software License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)
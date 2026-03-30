#!/usr/bin/env python3
"""Setup configuration for Flux Calculator CLI."""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as fh:
    long_description = fh.read()

with open('requirements.txt', 'r', encoding='utf-8') as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith('#')]

setup(
    name='fluxcalccli',
    version='1.0.0',
    author='fluxCalccli contributors',
    author_email='dev@fluxcalccli.io',
    description='Real-time blockchain gas price analyzer with alerts for BSC, Ethereum, and Polygon',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/fluxcalccli/fluxcalccli',
    project_urls={
        'Bug Tracker': 'https://github.com/fluxcalccli/fluxcalccli/issues',
        'Documentation': 'https://github.com/fluxcalccli/fluxcalccli#readme',
        'Source Code': 'https://github.com/fluxcalccli/fluxcalccli',
    },
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Financial and Insurance Industry',
        'Topic :: System :: Monitoring',
    ],
    python_requires='>=3.8',
    install_requires=requirements,
    entry_points={
        'console_scripts': [
            'flux-cli=main:cli',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)

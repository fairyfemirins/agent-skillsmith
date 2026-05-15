#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="agent-skillsmith",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.0.0",
        "PyYAML>=6.0.0",
        "Jinja2>=3.0.0",
        "requests>=2.0.0",
        "pytest>=7.0.0",
    ],
    entry_points={
        "console_scripts": [
            "skillsmith=skillsmith.cli:cli",
        ],
    },
    author="Femirins",
    description="Forge, Validate, and Publish Agent Skills with Ease.",
    license="MIT",
    keywords="agent skills cli automation",
    url="https://github.com/femirins/agent-skillsmith",
)
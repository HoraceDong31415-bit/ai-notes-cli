#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="ai-notes",
    version="0.1.0",
    description="Local-first intelligent note system with CLI",
    author="Horace",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "console_scripts": [
            "ai-notes=ai-notes:main",
        ],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
    ],
)

#!/usr/bin/env python3
"""
Setup script for AuthShield
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="authshield",
    version="1.0.0",
    author="Your Name",
    description="Real-time brute-force attack detection for SSH authentication logs",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/authshield",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: System Administrators",
        "Topic :: System :: Monitoring",
        "Topic :: System :: Systems Administration",
    ],
    python_requires=">=3.7",
    install_requires=[
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "authshield=authshield:main",
        ],
    },
)

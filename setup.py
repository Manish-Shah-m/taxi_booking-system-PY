"""
Setup configuration for Taxi Booking System
"""

from setuptools import setup, find_packages

setup(
    name="taxi-booking-system",
    version="1.0.0",
    description="A comprehensive taxi booking system with GUI",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        'python-dateutil>=2.8.2',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'taxi-console=main:main',
            'taxi-gui=gui_main:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Education',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)
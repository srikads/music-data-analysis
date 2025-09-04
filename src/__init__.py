"""
ListenBrainz Data Ingestion Package

A cross-platform Python solution for ingesting ListenBrainz music listening data into a DuckDB database.
"""

__version__ = "1.0.0"
__author__ = "Data Engineer"

from .etl import load_data_to_database

__all__ = [
    'load_data_to_database'
]
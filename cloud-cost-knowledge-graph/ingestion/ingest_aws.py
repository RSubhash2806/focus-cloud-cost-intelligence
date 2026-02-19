"""AWS cost data ingestion module."""

import pandas as pd
from typing import List, Dict

def load_aws_data(file_path: str) -> pd.DataFrame:
    """Load AWS cost data from Excel file."""
    pass

def transform_aws_data(data: pd.DataFrame) -> List[Dict]:
    """Transform AWS data to knowledge graph format."""
    pass

def ingest_to_graph(data: List[Dict]):
    """Ingest transformed data into Neo4j."""
    pass

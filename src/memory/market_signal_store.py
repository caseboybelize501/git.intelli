import chromadb
from datetime import datetime

class MarketSignalStore:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("market_signals")
    
    def store_signal(self, signal_type, category, signal_value, observed_at, outcome, accuracy):
        # Store signal in ChromaDB
        self.collection.add(
            documents=[signal_value],
            metadatas=[{
                "type": signal_type,
                "category": category,
                "observed_at": observed_at,
                "outcome": outcome,
                "accuracy": accuracy
            }],
            ids=[f"signal_{datetime.now().timestamp()}"]
        )
    
    def query_signal_patterns(self):
        # Query for signal patterns that predicted outcomes
        results = self.collection.query(
            query_texts=["what early signals predicted winners"],
            n_results=5
        )
        return results["metadatas"]
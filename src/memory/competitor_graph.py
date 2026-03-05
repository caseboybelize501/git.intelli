from neo4j import GraphDatabase
import os

class CompetitorGraph:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
    
    def close(self):
        self.driver.close()
    
    def create_competitor_node(self, name, features, pricing_model, target_segment):
        with self.driver.session() as session:
            session.write_transaction(
                self._create_competitor_node,
                name, features, pricing_model, target_segment
            )
    
    @staticmethod
    def _create_competitor_node(tx, name, features, pricing_model, target_segment):
        query = (
            "CREATE (c:Competitor {name: $name}) "
            "SET c.features = $features, c.pricing_model = $pricing_model, c.target_segment = $target_segment"
        )
        tx.run(query, name=name, features=features, pricing_model=pricing_model, target_segment=target_segment)
    
    def query_competitor_features(self, category):
        with self.driver.session() as session:
            result = session.read_transaction(
                self._query_competitor_features,
                category
            )
            return result
    
    @staticmethod
    def _query_competitor_features(tx, category):
        query = (
            "MATCH (c:Competitor)-[:TARGETS_SEGMENT]->(s:MarketSegment) "
            "WHERE s.category = $category "
            "RETURN c.name, c.features"
        )
        return tx.run(query, category=category)
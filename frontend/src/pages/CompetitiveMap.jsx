import React, { useEffect, useState } from 'react';

const CompetitiveMap = () => {
  const [competitors, setCompetitors] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/market/landscape')
      .then(res => res.json())
      .then(data => {
        setCompetitors(data.competitors);
        setLoading(false);
      });
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="competitive-map">
      <h2>Competitive Landscape</h2>
      <div className="competitor-grid">
        {competitors.map((competitor, index) => (
          <div key={index} className="competitor-card">
            <h3>{competitor.name}</h3>
            <p><strong>Features:</strong> {competitor.features.join(', ')}</p>
            <p><strong>Pricing:</strong> {competitor.pricing_model}</p>
            <p><strong>Team Size:</strong> {competitor.team_size_signals} members</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default CompetitiveMap;
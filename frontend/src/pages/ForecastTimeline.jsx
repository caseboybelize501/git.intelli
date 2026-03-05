import React, { useEffect, useState } from 'react';

const ForecastTimeline = () => {
  const [forecast, setForecast] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/forecast/current')
      .then(res => res.json())
      .then(data => {
        setForecast(data.forecast);
        setLoading(false);
      });
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="forecast-timeline">
      <h2>12-Month Forecast</h2>
      {forecast && (
        <div>
          <p><strong>Confidence:</strong> {forecast.confidence * 100}%</p>
          <div>
            <h3>Top Threats</h3>
            {forecast.top_threats.map((threat, index) => (
              <div key={index} className="threat-item">
                <p><strong>{threat.competitor}</strong>: {threat.basis}</p>
              </div>
            ))}
          </div>
          <div>
            <h3>Emerging Entrants</h3>
            {forecast.emerging_entrants.map((entrant, index) => (
              <div key={index} className="entrant-item">
                <p><strong>{entrant.repo_or_product}</strong>: {entrant.basis}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default ForecastTimeline;
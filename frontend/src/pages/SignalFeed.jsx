import React, { useEffect, useState } from 'react';

const SignalFeed = () => {
  const [signals, setSignals] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/signals/feed')
      .then(res => res.json())
      .then(data => {
        setSignals(data.signals);
        setLoading(false);
      });
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="signal-feed">
      <h2>Recent Signals</h2>
      <div className="signals-list">
        {signals.map((signal, index) => (
          <div key={index} className="signal-item">
            <h3>{signal.title}</h3>
            <p><strong>Points:</strong> {signal.points}</p>
            <p><strong>Comments:</strong> {signal.comments}</p>
            <p><strong>Traction Score:</strong> {signal.score}</p>
            <a href={signal.url} target="_blank">View</a>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SignalFeed;
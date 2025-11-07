// agent/express_agent.js
const fetch = require('node-fetch');
const { v4: uuidv4 } = require('uuid');

function trackAPI(collectorUrl) {
  return (req, res, next) => {
    const start = process.hrtime.bigint();
    res.on('finish', () => {
      const latencyMs = Number((process.hrtime.bigint() - start) / 1000000n);
      const event = {
        event_id: uuidv4(),
        timestamp: new Date().toISOString(),
        method: req.method,
        path: req.path,
        status: res.statusCode,
        latency_ms: latencyMs,
        user_agent: req.headers['user-agent'] || '',
        client_ip: req.ip,
        source: process.env.APP_NAME || 'node-app'
      };
      fetch(`${collectorUrl}/collect`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(event)
      }).catch(err => console.error('Collector error', err));
    });
    next();
  };
}

module.exports = trackAPI;

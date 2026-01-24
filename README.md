# Ecobee
- port 5002

# Hubitat
- Greenhouse Maker API

# Hubitat2Prom: 
https://github.com/BudgetSmartHome/hubitat2prom


port 5000 

Docker
.env file:
- HE_URI
- HE_TOKEN
- HE_METRICS


```docker run --rm --env-file .env -p 5000:5000 ghcr.io/budgetsmarthome/hubitat2prom:latest```

# Prometheus
- prom/prometheus:latest
- port 9090
- yml configurations
- run prometheus.exe

# Grafana
- grafana/grafana:latest
- custom.ini to customize for port 8080
- run grafana.exe server
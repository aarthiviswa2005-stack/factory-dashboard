# Factory Telemetry Analytics Dashboard

Analyzed 160,000+ machine telemetry records from 4 global factories to identify downtime patterns.

## Tech Stack
- Python 3
- JSON data processing
- Data Analysis

## Factories Analyzed
- Daikibo Factory Meiyo (Tokyo, Japan)
- Daikibo Factory Seiko (Osaka, Japan)
- Daikibo Berlin (Berlin, Germany)
- Daikibo Shenzhen (Shenzhen, China)

## Key Findings
- Analyzed 160,704 telemetry records from May 2021
- Each unhealthy machine status = 10 minutes downtime
- Daikibo Factory Seiko had highest downtime: 480 minutes
- LaserWelder was the most problematic machine in Seiko factory

## How It Works
1. Loads JSON telemetry data
2. Filters unhealthy status records
3. Calculates total downtime per factory and per device type
4. Identifies worst performing factory and machines

## Built As Part Of
Deloitte Data Analytics Virtual Experience — Forage (June 2026)

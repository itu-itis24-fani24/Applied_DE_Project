# Containerized ETL Pipeline with NiFi, PostgreSQL, Elasticsearch, Kibana

## Team
- Reian Fani
- Mehmet Karakuzu
- Achraf Baba

## Technologies
- Docker Compose
- Apache NiFi
- PostgreSQL + pgAdmin
- Elasticsearch + Kibana

## Setup
1. Clone this repository
2. Run `docker-compose up -d --build`
3. Access services:
   - NiFi: http://localhost:8080
   - pgAdmin: http://localhost:5050 (admin@pipeline.com / admin123)
   - Kibana: http://localhost:5601

## Data Generation
Run `python3 scripts/generate_data.py` to create a CSV file in `data/` folder.

## NiFi Flow
Import the flow from `nifi/flow.json.gz` (if available) or recreate as described in the report.

## Results
- PostgreSQL: 10,005 records
- Elasticsearch: 269,404 documents
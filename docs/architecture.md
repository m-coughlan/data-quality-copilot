# Architecture

## High-Level Flow

Source Data
    ↓
Spark Processing
    ↓
Iceberg Tables
    ↓
Data Quality Validation
    ↓
Anomaly Detection
    ↓
AI Investigation
    ↓
Reporting

## Components

### Ingestion Layer
Processes source data and stores it in Iceberg tables.

### Data Quality Layer
Applies quality rules and records failures.

### Anomaly Detection Layer
Identifies unusual patterns in business data.

### Investigation Layer
Uses AI to generate explanations and recommendations.

### Reporting Layer
Provides visibility of quality status and incidents.
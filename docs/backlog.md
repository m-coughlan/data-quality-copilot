#Data Quality Copilot Backlog

##Epic 1: Data Generation
###P1
 Build data generation framework
 Generate corrupted customers dataset
 Generate corrupted geolocation dataset
 Generate corrupted orders dataset
 Generate corrupted order items dataset
 Generate corrupted order payments dataset
 Generate corrupted order reviews dataset
 Generate corrupted products dataset
 Generate corrupted sellers dataset
###P2
 Parameterise corruption rates
 Generate corruption summary report

##Epic 2: Ingestion Layer
###P1
 Create Spark ingestion framework
 Load raw datasets
 Load corrupted datasets
 Create Bronze Iceberg tables
 Build ingestion logging
###P2
 Add data lineage metadata
 Capture ingestion statistics

##Epic 3: Data Quality Framework
###P1
 Initialise dbt project
 Create source definitions
 Implement not-null tests
 Implement unique tests
 Implement relationship tests
 Implement accepted-value tests
###P2
 Create custom temporal tests
 Create geolocation validation tests
 Create quality score calculations

##Epic 4: Silver Layer
###P1
 Build cleaned customer model
 Build cleaned orders model
 Build cleaned payments model
 Build cleaned products model
###P2
 Add quality status columns
 Add audit metadata

##Epic 5: AI Investigation
###P1
 Read dbt test results
 Generate incident summaries
 Generate root cause suggestions
 Create remediation recommendations
###P2
 Group failures by domain
 Prioritise failures by severity

##Epic 6: Reporting
###P1
 Data quality dashboard
 Rule pass/fail reporting
 Quality trend reporting
###P2
 Incident dashboard
 Executive summary dashboard

##Epic 7: Documentation
###P1
 Add architecture diagram
 Add ingestion documentation
 Add dbt documentation
 Add AI investigation documentation
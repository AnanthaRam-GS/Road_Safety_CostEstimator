Project Title:
Road Safety Material Cost Estimator

Overview:
This project provides an automated system for identifying road safety issues from a PDF-based site inspection report and recommending appropriate interventions based on IRC standards. The system estimates material quantities, checks IRC compliance, computes costs, and generates structured outputs including JSON, Excel, and PDF reports. The tool is designed to support government agencies, auditors, and road safety engineers in efficiently analyzing safety deficiencies and preparing intervention plans.

Key Features:

Automated Issue Extraction:
The system parses site inspection reports in PDF format and extracts issue statements using bullet detection and text filtering techniques.

Rule-Based and Semantic Classification:
Each extracted issue is classified into a predefined intervention category using a combined rule-based and semantic classifier. Examples include sign installation, road marking repainting, pothole repair, road studs, solar blinker maintenance, and FMM/delineator installation.

Quantity Computation Engine:
A dedicated computation module calculates the quantity requirements for each intervention category. Calculations follow IRC standards wherever applicable.

Examples include:

Signboard area, retroreflective sheeting, pole height, and foundation
Thermoplastic paint quantities for markings
Stud count based on spacing
Pothole repair volume and material composition
Street lighting units based on corridor length
Repetitive markers such as FMM and delineators

Cost Estimation:
The system generates detailed material cost estimates using predefined cost tables. The total cost for each intervention is computed and displayed.

IRC Validation Framework:
Extracted interventions are validated against relevant IRC clauses. Any deviations or non-compliances are displayed as alerts.

Engineering Justification Notes:
For every intervention, a structured engineering note is generated referencing the applicable IRC code, clause, and purpose of the intervention.

Exportable Outputs:
The system exports three formats:
JSON dataset containing all processed issue details
Excel sheet summarizing interventions, quantities, costs, and IRC references
Professionally formatted PDF report

Enhanced UI with Theming:
The application includes:

A professional header bar with institutional branding
A centered upload section with adjustable parameters
A dark-themed interface with orange accent highlights
Sidebar exclusively for output downloads
Clean issue cards with structured details

Technical Architecture:

Frontend:
Built using Streamlit to provide an interactive and responsive web interface.

Components include:
PDF upload area
Parameter inputs for corridor and curve lengths
Dynamic issue cards
Tabs for quantities, cost breakdown, IRC reference, and engineering note
Export buttons for final reports

Backend Modules:
a. semantic_classifier.py
Handles text classification based on pattern matching and semantic rules.

b. intervention_mapper.py
Manages lookup of intervention metadata, category determination, and rule mapping.

c. quantity_engine.py
Computes material quantities for all supported interventions based on IRC guidelines and fallback logic.

d. cost_engine.py
Computes costs using material cost tables and calculates total values.

e. irc_engine.py
Retrieves IRC clause references and validates computed quantities against IRC constraints.

f. output_engine.py
Creates structured summary documents and handles export formatting.

g. PDF Generation
Uses ReportLab to produce a formatted PDF containing intervention summaries.

Data Files:
The system relies on two key CSV files:
irc_standards.csv: IRC rules and clause information
intervention_master.csv: Master intervention definitions and attributes

Usage Instructions:

Launch the application using Streamlit:
streamlit run app.py

Upload a road safety audit report in PDF format.
Enter the optional parameters for curve length and corridor length.
Review extracted issues and validate their automatically assigned interventions.
Inspect computed quantities, cost breakdown, and IRC references for each item.
Download the final JSON dataset, Excel report, and compiled PDF from the sidebar.

System Requirements:
Python 3.8 or above

Required libraries:
streamlit
pandas
pdfplumber
reportlab
numpy
regex
(Additional modules as required by the project)

Intended Users:

Road safety auditors
Government engineers
Transportation planners
Highway authorities
Consultancy firms involved in road safety assessments
Academic institutions conducting road safety research

Future Enhancements:
Integration of machine learning-based OCR for scanned PDFs
LLM-driven intervention reasoning
GIS-based location mapping for issues
AutoCAD-compatible output for engineering drawings
Dashboard analytics for large-scale corridor studies

Acknowledgment:
This project has been developed for the IIT Madras National Road Safety Hackathon and is aligned with Indian Roads Congress (IRC) guidelines for safety engineering and roadway design.
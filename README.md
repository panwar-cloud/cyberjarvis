# CyberJarvis – Agentic AI Cybersecurity Assistant

## Overview

CyberJarvis is an Agentic AI-based cybersecurity assistant that autonomously monitors network activity, analyzes security logs, performs threat intelligence lookups, maps detections to MITRE ATT&CK techniques, generates incidents, produces reports, and maintains memory of previously detected threats.

## Features

### Network Monitoring

* Detects active network connections
* Identifies newly observed remote IPs

### Threat Intelligence

* VirusTotal integration
* IP reputation analysis
* Risk classification

### Log Analysis

* Failed login detection
* Brute force attack detection
* Detection rule engine

### MITRE ATT&CK Mapping

* T1110 – Brute Force
* T1071 – Application Layer Protocol

### Incident Response

* Automatic incident generation
* Voice alerts
* Risk scoring

### Reporting

* Security reports
* Daily executive reports
* SOC Dashboard

### Agentic AI Capabilities

* Observe
* Reason
* Decide
* Act
* Report
* Learn

## Architecture

Network Monitor
↓
Threat Intelligence
↓
Risk Engine
↓
MITRE Mapping
↓
Incident Creation
↓
Dashboard
↓
Daily Reports

## Technology Stack

* Python
* Flask
* VirusTotal API
* SpeechRecognition
* pyttsx3
* HTML/CSS
* MITRE ATT&CK Framework

## Project Structure

CyberJarvis/
├── agent/
├── alerts/
├── assistant/
├── dashboard/
├── log_analysis/
├── network/
├── reports/
├── sample_logs/
├── threat_intel/
└── main.py

## Future Enhancements

* Email Alerts
* Dashboard Analytics
* Threat Hunting Module
* SIEM Integration
* Automated Response Actions

## Author

Paramjeet Singh

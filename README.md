# LinguaFlow — AI Translation & Localization Platform

A modern translation management platform built with Flask and Jinja2, featuring AI-powered translation agents, split-pane editor, translation memory, and quality metrics.

## Features
- **Split-Pane Translator** — side-by-side source/target editor with inline editing
- **4 AI Agents** — Translator MiMo V2.5 Pro (6.8M tokens), Context Analyzer (4.2M), Quality Checker (3.1M), Glossary Manager (2.4M)
- **Translation Memory** — reusable segments with match scores and usage counts
- **Quality Metrics** — animated ring charts for accuracy, fluency, terminology, and overall scores
- **3 Demo Projects** — EcoSmart Mobile App, FinDash Documentation, MedConnect UI Strings
- **5 Language Pairs** — EN→ES, EN→FR, EN→DE, EN→JA, EN→ZH

## Quick Start
```bash
export PYTHONPATH=/tmp/nexusflow-libs
pip install -r requirements.txt
python app.py
```
Visit http://localhost:5800

## Tech Stack
- Python / Flask / Jinja2
- Dark teal (#0a1a17) + green accents (#10b981, #34d399)
- Responsive CSS grid layout
- Vanilla JavaScript

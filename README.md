# Vocallabs Cold Outreach Pipeline

A fully automated cold-email outreach pipeline built for Vocallabs SDE Intern Assignment.

## What it does
One domain input → finds lookalike companies → finds decision makers → resolves emails → sends personalized outreach emails. Zero manual steps.

## Pipeline Stages
- **Stage 1 - Ocean.io**: Finds lookalike companies from seed domain
- **Stage 2 - Prospeo**: Finds C-suite/VP decision makers + verified emails
- **Stage 3 - Eazyreach**: Fallback email resolver via LinkedIn URLs
- **Stage 4 - Brevo**: Sends personalized outreach emails

## Features
- Single command execution
- Automatic deduplication
- Safety checkpoint before sending
- CSV export of all results
- Pipeline summary report
- Error handling and rate limit management

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/vocallabs-pipeline.git
cd vocallabs-pipeline
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API keys
Create `.env` file:
OCEAN_API_KEY=your_key
PROSPEO_API_KEY=your_key
BREVO_API_KEY=your_key
EAZYREACH_API_KEY=your_key
SENDER_EMAIL=your@domain.com
SENDER_NAME=Your Name

### 4. Run
```bash
python main.py
```

## Tech Stack
- Python 3.10
- Ocean.io API
- Prospeo API
- Eazyreach API
- Brevo API

## Author
HM Abhishek | abhihiremath18@gmail.com
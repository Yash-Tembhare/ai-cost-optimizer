# 🤖 AI-Powered Infrastructure Cost Optimizer

An intelligent DevOps tool that uses **Google Gemini AI** to analyze cloud infrastructure and provide actionable cost optimization recommendations.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Docker](https://img.shields.io/badge/Docker-Ready-brightgreen)
![AI](https://img.shields.io/badge/AI-Gemini-orange)
![Free](https://img.shields.io/badge/API-100%25%20Free-success)

## 🎯 Features

- ✅ AI-powered analysis using Google Gemini Pro
- ✅ **100% FREE** - No credit card required!
- ✅ Docker containerized for easy deployment
- ✅ Beautiful CLI output with Rich library
- ✅ Automated JSON report generation
- ✅ Identifies unused resources and optimization opportunities
- ✅ Estimates monthly savings potential

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose installed
- Free Gemini API key from Google

### Get Free API Key
1. Visit: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy your key (starts with `AIzaSy...`)

### Installation

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-cost-optimizer.git
cd ai-cost-optimizer
```

2. Create `.env` file
```bash
echo "GEMINI_API_KEY=your_key_here" > .env
```

3. Run the optimizer
```bash
docker-compose up --build
```

## 📊 Sample Output
# 🚀 Nova Pro Model Testing Framework for Financial News Analysis

This framework tests the Nova Pro model's capabilities on three key financial NLP tasks:

## 🎯 Tasks Covered

### 1. **Target Sentiment Analysis**
- Analyzes sentiment specifically toward investment banks mentioned in financial news
- Returns sentiment score (-1.0 to +1.0) and label (Positive/Negative/Neutral)
- Focuses on how news affects the BANK, not companies they analyze

### 2. **Keyword Extraction**
- Extracts financial keywords in 6 categories:
  - Investment Banks
  - Financial Actions (upgrade, downgrade, etc.)
  - Financial Instruments (stocks, bonds, ratings)
  - Companies (non-bank corporations)
  - Financial Metrics (dollar amounts, percentages)
  - Regulatory Terms (SEC, investigation, etc.)

### 3. **Named Entity Recognition (NER)**
- Identifies PERSON and ORGANIZATION entities
- Provides confidence scores and entity types
- Includes ticker symbols and role information

## 📁 Files Structure

```
├── nova_pro_integration.py    # Main testing framework
├── nova_pro_demo.py          # Demo and CLI interface
├── sample_investment_news.csv # Sample data (from existing pipeline)
└── nova_pro_results/         # Output directory for results
```

## 🚀 Quick Start

### 1. Interactive Demo
```bash
python nova_pro_demo.py
```
This launches an interactive menu with all testing options.

### 2. Quick Test with Built-in Data
```bash
python nova_pro_demo.py --quick
```

### 3. Test with CSV File
```bash
python nova_pro_demo.py --csv sample_investment_news.csv
```

### 4. View Optimized Prompts
```bash
python nova_pro_demo.py --prompts
```

### 5. Compare with Existing Pipeline
```bash
python nova_pro_demo.py --compare
```

## 🔑 API Setup

### Environment Variable
```bash
export NOVA_PRO_API_KEY="your-api-key-here"
```

### Or create `.env` file:
```
NOVA_PRO_API_KEY=your-api-key-here
```

**Note**: Currently runs in simulation mode. Replace the `call_nova_pro_api()` method with actual API calls.

## 📊 Sample Prompts & Expected Outputs

### Target Sentiment Example

**Input**: "Goldman Sachs raises Apple target to $200 from $180 citing strong iPhone sales"

**Prompt Structure**:
```
You are a financial news sentiment analyzer. Analyze sentiment toward investment banks.

Text: "[news text]"

Guidelines:
- "Bank upgrades Company" → Neutral for bank (routine business)
- "Bank stock rises/falls" → Positive/Negative for bank
- "Regulator investigates Bank" → Negative for bank

Respond in JSON:
{
    "target_bank": "specific bank name or None",
    "sentiment_score": -1.0 to +1.0,
    "sentiment_label": "Positive/Negative/Neutral",
    "reasoning": "brief explanation"
}
```

**Expected Response**:
```json
{
    "target_bank": "Goldman Sachs",
    "sentiment_score": 0.0,
    "sentiment_label": "Neutral",
    "reasoning": "Routine analyst coverage, neutral for the bank"
}
```

### Keyword Extraction Example

**Expected Response**:
```json
{
    "investment_banks": ["Goldman Sachs"],
    "financial_actions": ["raises"],
    "financial_instruments": ["target"],
    "companies": ["Apple"],
    "financial_metrics": ["$200", "$180"],
    "regulatory_terms": []
}
```

### NER Example

**Expected Response**:
```json
{
    "persons": [],
    "organizations": [
        {
            "name": "Goldman Sachs",
            "type": "investment_bank",
            "ticker": "GS",
            "confidence": 0.98
        },
        {
            "name": "Apple",
            "type": "company",
            "ticker": "AAPL",
            "confidence": 0.95
        }
    ]
}
```

## 🔧 Integration with Actual Nova Pro API

### Replace Simulation Code

In `nova_pro_integration.py`, update the `call_nova_pro_api()` method:

```python
def call_nova_pro_api(self, prompt: str, task_type: str = "general"):
    import requests
    
    headers = {
        "Authorization": f"Bearer {self.api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "nova-pro",
        "prompt": prompt,
        "task_type": task_type,
        "max_tokens": 500,
        "temperature": 0.1
    }
    
    response = requests.post(
        f"{self.base_url}/completion",
        headers=headers,
        json=payload
    )
    
    return response.json()
```

## 📈 Results Analysis

### Key Metrics

1. **Success Rate**: Percentage of valid JSON responses
2. **Processing Time**: Average response time per task
3. **Accuracy**: Comparison with expected/ground truth results
4. **Task-Specific Metrics**:
   - Sentiment: Bank identification accuracy, sentiment agreement
   - Keywords: Precision/Recall for each category
   - NER: Entity detection and classification accuracy

### Output Files

- **Detailed Results**: `nova_pro_comprehensive_test_[timestamp].csv`
- **Summary CSV**: `nova_pro_summary_[timestamp].csv`
- **Comparison**: `comparison_[timestamp].csv` (when comparing with existing pipeline)

## 📊 Performance Expectations

Based on simulation with financial news patterns:

| Task               | Expected Accuracy | Avg Response Time | Key Strengths          |
|--------------------|-------------------|-------------------|------------------------|
| Target Sentiment   |        85%+       | 0.5-1.0s          | Context understanding  |
| Keyword Extraction |        90%+       | 0.3-0.8s          | Category organization  |
| NER                |        80%+       | 0.4-0.9s          | Financial entity types |

🔬 Comparison with Existing Pipeline

The framework can compare Nova Pro results with the existing spaCy-based pipeline:

- **Sentiment Analysis**: Nova Pro vs GPT-3.5-turbo + rule-based
- **Entity Recognition**: Nova Pro vs spaCy NER models
- **Processing Speed**: Nova Pro API vs local processing
- **Accuracy**: Side-by-side comparison on same test data

## 💡 Usage Tips

### For Best Results
1. **Use specific prompts**: The framework provides optimized prompts for financial context
2. **Batch processing**: Test multiple samples to get reliable metrics
3. **Error handling**: Framework includes robust parsing and error handling
4. **Rate limiting**: Built-in delays to respect API limits

### Customization
- Modify `INVESTMENT_BANKS` list for your specific use case
- Adjust prompt templates for different financial domains
- Add custom evaluation metrics for your requirements

## 🚪 Next Steps

1. **Set up Nova Pro API credentials**
2. **Run tests with your financial news data**
3. **Compare results with existing methods**
4. **Fine-tune prompts based on results**
5. **Integrate into production pipeline**

## 📞 Support

For questions about:
- **Framework usage**: Check the interactive demo and examples
- **Nova Pro API**: Refer to Nova Pro documentation
- **Integration issues**: Review the integration guide in demo

---

**Ready to test Nova Pro on your financial news data? Run the demo and see the results! 🚀**

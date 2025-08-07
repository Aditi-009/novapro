#!/usr/bin/env python3
"""
Nova Pro Model Integration - Simplified CSV Output Version
Focuses on essential outputs in CSV format with minimal columns
"""

import os
import sys
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import time
import re
from pathlib import Path
import json

# Import from existing modules
try:
    from task24 import load_csv_with_encoding, INVESTMENT_BANKS
    from bankllm import extract_bank_from_text
except ImportError:
    print("⚠️ Could not import from existing modules. Using standalone mode.")
    INVESTMENT_BANKS = [
        "Goldman Sachs", "JP Morgan", "JPMorgan", "Bank of America", 
        "Morgan Stanley", "Citigroup", "Barclays", "Credit Suisse", 
        "Deutsche Bank", "UBS", "Wells Fargo", "HSBC"
    ]

class NovaProCSVIntegration:
    """
    Simplified Nova Pro integration that outputs essential results in CSV format
    """
    
    def __init__(self, api_key: str = None, base_url: str = None):
        self.api_key = api_key or os.getenv("NOVA_PRO_API_KEY")
        self.base_url = base_url or "https://api.nova-pro.com/v1"
        
        if not self.api_key:
            print("⚠️ Nova Pro API key not found. Running in simulation mode.")
        
    def call_nova_pro_api(self, prompt: str, task_type: str = "general") -> Dict[str, Any]:
        """
        Call Nova Pro API (placeholder - replace with actual API client)
        """
        if not self.api_key:
            return self._simulate_nova_pro_response(prompt, task_type)
        
        try:
            # TODO: Replace with actual Nova Pro API call
            # Actual API implementation would go here
            return self._simulate_nova_pro_response(prompt, task_type)
            
        except Exception as e:
            print(f"❌ Nova Pro API call failed: {e}")
            return {"error": str(e)}
    
    def _simulate_nova_pro_response(self, prompt: str, task_type: str) -> Dict[str, Any]:
        """Simulate Nova Pro response for testing purposes"""
        
        # Extract text from prompt for analysis
        text_match = re.search(r'Text: "(.*?)"', prompt)
        if not text_match:
            return {"error": "Could not extract text from prompt"}
        
        text = text_match.group(1)
        
        if task_type == "target_sentiment":
            return self._simulate_sentiment_response(text)
        elif task_type == "keyword_extraction":
            return self._simulate_keyword_response(text)
        elif task_type == "ner":
            return self._simulate_ner_response(text)
        else:
            return {"error": "Unknown task type"}
    
    def _simulate_sentiment_response(self, text: str) -> Dict[str, Any]:
        """Simulate sentiment analysis response"""
        # Find bank in text
        target_bank = "None"
        for bank in INVESTMENT_BANKS:
            if bank.lower() in text.lower():
                target_bank = bank
                break
        
        # Simple sentiment analysis
        positive_words = ['raises', 'upgrades', 'buy', 'boosts', 'strong', 'beats', 'improves', 'dividend']
        negative_words = ['cuts', 'downgrades', 'falls', 'investigates', 'probe', 'disappointing', 'violations']
        
        text_lower = text.lower()
        pos_score = sum(2 if word in text_lower else 0 for word in positive_words)
        neg_score = sum(2 if word in text_lower else 0 for word in negative_words)
        
        if pos_score > neg_score:
            sentiment_score = min(0.8, 0.3 + pos_score * 0.1)
            sentiment_label = "Positive"
        elif neg_score > pos_score:
            sentiment_score = max(-0.8, -0.3 - neg_score * 0.1)
            sentiment_label = "Negative"
        else:
            sentiment_score = 0.0
            sentiment_label = "Neutral"
        
        return {
            "content": json.dumps({
                "target_bank": target_bank,
                "sentiment_score": sentiment_score,
                "sentiment_label": sentiment_label
            })
        }
    
    def _simulate_keyword_response(self, text: str) -> Dict[str, Any]:
        """Simulate keyword extraction response"""
        # Extract banks
        banks = [bank for bank in INVESTMENT_BANKS if bank.lower() in text.lower()]
        
        # Extract actions
        actions = []
        action_words = ['raises', 'cuts', 'upgrades', 'downgrades', 'initiates', 'boosts', 
                       'falls', 'investigates', 'beats', 'improves', 'probe']
        for action in action_words:
            if action in text.lower():
                actions.append(action)
        
        # Extract companies
        companies = []
        company_words = ['Apple', 'Tesla', 'Meta', 'Nvidia', 'Microsoft', 'Amazon']
        for company in company_words:
            if company in text:
                companies.append(company)
        
        # Extract financial metrics
        metrics = re.findall(r'\$\d+|\d+%', text)
        
        return {
            "content": json.dumps({
                "investment_banks": banks,
                "financial_actions": actions,
                "companies": companies,
                "financial_metrics": metrics
            })
        }
    
    def _simulate_ner_response(self, text: str) -> Dict[str, Any]:
        """Simulate NER response"""
        organizations = []
        
        # Find investment banks
        for bank in INVESTMENT_BANKS:
            if bank.lower() in text.lower():
                organizations.append({
                    "name": bank,
                    "type": "investment_bank"
                })
        
        # Find other companies
        company_entities = ['Apple', 'Tesla', 'Meta', 'Nvidia', 'Microsoft', 'Amazon']
        
        for company in company_entities:
            if company in text:
                organizations.append({
                    "name": company,
                    "type": "company"
                })
        
        return {
            "content": json.dumps({
                "organizations": organizations
            })
        }
    
    def analyze_text_batch(self, texts: List[str]) -> pd.DataFrame:
        """
        Analyze a batch of texts and return results in a single DataFrame
        """
        results = []
        
        print(f"🎯 Analyzing {len(texts)} texts with Nova Pro...")
        
        for i, text in enumerate(texts):
            print(f"[{i+1}/{len(texts)}] Processing: {text[:50]}...")
            
            # Initialize row data
            row = {
                'text': text[:100] + "..." if len(text) > 100 else text,  # Truncated text
                'bank_identified': 'None',
                'sentiment_label': 'Unknown',
                'sentiment_score': 0.0,
                'financial_actions': '',
                'companies_mentioned': '',
                'organizations_found': '',
                'processing_status': 'Success'
            }
            
            try:
                # Task 1: Target Sentiment Analysis
                sentiment_prompt = f"""
Analyze sentiment toward investment banks in this text.
Text: "{text}"
Respond in JSON: {{"target_bank": "bank name or None", "sentiment_score": -1.0 to 1.0, "sentiment_label": "Positive/Negative/Neutral"}}
"""
                sentiment_response = self.call_nova_pro_api(sentiment_prompt, "target_sentiment")
                
                if "content" in sentiment_response:
                    try:
                        sentiment_data = json.loads(sentiment_response["content"])
                        row['bank_identified'] = sentiment_data.get('target_bank', 'None')
                        row['sentiment_label'] = sentiment_data.get('sentiment_label', 'Unknown')
                        row['sentiment_score'] = sentiment_data.get('sentiment_score', 0.0)
                    except json.JSONDecodeError:
                        pass
                
                # Task 2: Keyword Extraction
                keyword_prompt = f"""
Extract financial keywords from this text.
Text: "{text}"
Respond in JSON: {{"investment_banks": [], "financial_actions": [], "companies": [], "financial_metrics": []}}
"""
                keyword_response = self.call_nova_pro_api(keyword_prompt, "keyword_extraction")
                
                if "content" in keyword_response:
                    try:
                        keyword_data = json.loads(keyword_response["content"])
                        row['financial_actions'] = ', '.join(keyword_data.get('financial_actions', []))
                        row['companies_mentioned'] = ', '.join(keyword_data.get('companies', []))
                    except json.JSONDecodeError:
                        pass
                
                # Task 3: NER
                ner_prompt = f"""
Find organizations in this financial text.
Text: "{text}"
Respond in JSON: {{"organizations": [{{"name": "org_name", "type": "investment_bank/company"}}]}}
"""
                ner_response = self.call_nova_pro_api(ner_prompt, "ner")
                
                if "content" in ner_response:
                    try:
                        ner_data = json.loads(ner_response["content"])
                        orgs = [org['name'] for org in ner_data.get('organizations', [])]
                        row['organizations_found'] = ', '.join(orgs)
                    except json.JSONDecodeError:
                        pass
                
            except Exception as e:
                row['processing_status'] = f'Error: {str(e)}'
            
            results.append(row)
            time.sleep(0.1)  # Rate limiting
        
        return pd.DataFrame(results)
    
    def process_csv_file(self, input_file: str, output_file: str = None, max_samples: int = None) -> str:
        """
        Process CSV file and save results to another CSV file
        """
        print("🚀 Nova Pro CSV Processing")
        print("=" * 50)
        
        # Load data
        try:
            if input_file.endswith('.csv'):
                df = pd.read_csv(input_file, encoding='cp1252')
                if 'text' not in df.columns:
                    raise ValueError("CSV must have 'text' column")
                
                texts = df['text'].tolist()
                if max_samples:
                    texts = texts[:max_samples]
                    
                print(f"✅ Loaded {len(texts)} texts from {input_file}")
            else:
                raise FileNotFoundError("CSV file required")
                
        except Exception as e:
            print(f"⚠️ Could not load {input_file}: {e}")
            print("Using built-in sample data...")
            texts = self._get_sample_data()
            if max_samples:
                texts = texts[:max_samples]
        
        # Process texts
        start_time = time.time()
        results_df = self.analyze_text_batch(texts)
        end_time = time.time()
        
        # Generate output filename if not provided
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"nova_pro_results_{timestamp}.csv"
        
        # Save results
        results_df.to_csv(output_file, index=False)
        
        # Print summary
        total_time = end_time - start_time
        successful_analyses = len(results_df[results_df['processing_status'] == 'Success'])
        banks_identified = len(results_df[results_df['bank_identified'] != 'None'])
        
        print(f"\n📊 Processing Summary:")
        print(f"   Total texts processed: {len(results_df)}")
        print(f"   Successful analyses: {successful_analyses}")
        print(f"   Banks identified: {banks_identified}")
        print(f"   Processing time: {total_time:.2f} seconds")
        print(f"   Average time per text: {total_time/len(results_df):.3f} seconds")
        
        # Sentiment distribution
        sentiment_counts = results_df['sentiment_label'].value_counts()
        print(f"\n🎯 Sentiment Distribution:")
        for sentiment, count in sentiment_counts.items():
            print(f"   {sentiment}: {count} ({count/len(results_df)*100:.1f}%)")
        
        print(f"\n💾 Results saved to: {output_file}")
        return output_file
    
    def _get_sample_data(self) -> List[str]:
        """Get sample financial news data for testing"""
        return [
            "Goldman Sachs raises Apple target to $200 from $180 citing strong iPhone sales",
            "SEC investigates JP Morgan for potential trading violations in mortgage securities", 
            "Morgan Stanley upgrades Tesla to Buy with $300 price target",
            "Barclays downgrades Meta to Underweight citing advertising headwinds",
            "Bank of America initiates coverage on Nvidia with Buy rating and $150 target",
            "UBS cuts Wells Fargo target to $45 from $50 on credit concerns",
            "Credit Suisse faces regulatory probe over risk management failures",
            "Citigroup stock falls 3% after disappointing quarterly earnings report",
            "Deutsche Bank boosts renewable energy financing by 25% in Q3",
            "HSBC raises dividend following strong capital position improvement"
        ]

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Nova Pro CSV Analysis - Financial News")
    parser.add_argument("--input", "-i", default="sample_investment_news.csv", 
                       help="Input CSV file path")
    parser.add_argument("--output", "-o", help="Output CSV file path (auto-generated if not specified)")
    parser.add_argument("--max-samples", "-n", type=int, help="Maximum number of samples to process")
    parser.add_argument("--api-key", "-k", help="Nova Pro API key")
    
    args = parser.parse_args()
    
    print("🎯 Nova Pro Financial News Analysis - CSV Output")
    print("=" * 55)
    
    # Initialize integration
    integration = NovaProCSVIntegration(api_key=args.api_key)
    
    # Process CSV file
    output_file = integration.process_csv_file(
        args.input, 
        args.output, 
        args.max_samples
    )
    
    print(f"\n✅ Analysis completed successfully!")
    print(f"📁 Results saved to: {output_file}")
    
    # Show sample of results
    try:
        results_df = pd.read_csv(output_file)
        print(f"\n📋 Sample Results (first 3 rows):")
        print(results_df[['text', 'bank_identified', 'sentiment_label', 'financial_actions']].head(3).to_string(index=False))
        
        print(f"\n📊 Column Summary:")
        for col in results_df.columns:
            non_empty = len(results_df[results_df[col] != '']) if results_df[col].dtype == 'object' else len(results_df)
            print(f"   {col}: {non_empty} non-empty values")
            
    except Exception as e:
        print(f"⚠️ Could not display sample results: {e}")
    
    return output_file

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("🎯 Running Nova Pro CSV Analysis with Default Settings...")
        integration = NovaProCSVIntegration()
        output_file = integration.process_csv_file("sample_investment_news.csv", max_samples=20)
        print(f"✅ Results saved to: {output_file}")
    else:
        main()
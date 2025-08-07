#!/usr/bin/env python3
"""
Nova Pro CSV Demo - Quick demonstration of the streamlined CSV output
"""

import pandas as pd
from nova_pro_integration import NovaProCSVIntegration

def demo_csv_output():
    """Demonstrate the CSV output format with sample data"""
    
    print("🎯 NOVA PRO CSV OUTPUT DEMONSTRATION")
    print("=" * 50)
    
    # Initialize integration
    integration = NovaProCSVIntegration()
    
    # Sample texts for demo
    sample_texts = [
        "Goldman Sachs raises Apple target to $200 from $180 citing strong iPhone sales",
        "SEC investigates JP Morgan for potential trading violations",
        "Morgan Stanley upgrades Tesla to Buy with $300 price target",
        "Citigroup stock falls 3% after disappointing quarterly earnings"
    ]
    
    print(f"📊 Processing {len(sample_texts)} sample texts...")
    
    # Process the sample texts
    results_df = integration.analyze_text_batch(sample_texts)
    
    # Display results
    print(f"\n📋 RESULTS - CSV FORMAT:")
    print("=" * 50)
    print(results_df.to_string(index=False))
    
    # Save to CSV file
    output_file = "nova_pro_demo_results.csv"
    results_df.to_csv(output_file, index=False)
    
    print(f"\n💾 Results saved to: {output_file}")
    
    # Show column information
    print(f"\n📊 OUTPUT COLUMNS EXPLANATION:")
    print("=" * 40)
    
    column_explanations = {
        'text': 'Input text (truncated if >100 chars)',
        'bank_identified': 'Investment bank found in sentiment analysis',
        'sentiment_label': 'Sentiment toward the bank (Positive/Negative/Neutral)',
        'sentiment_score': 'Numerical sentiment score (-1.0 to +1.0)',
        'financial_actions': 'Financial actions found (raises, cuts, upgrades, etc.)',
        'companies_mentioned': 'Non-bank companies mentioned',
        'organizations_found': 'All organizations identified by NER',
        'processing_status': 'Success/Error status'
    }
    
    for col, explanation in column_explanations.items():
        print(f"   {col:20}: {explanation}")
    
    # Summary statistics
    print(f"\n📈 QUICK STATISTICS:")
    print("=" * 30)
    print(f"   Total texts: {len(results_df)}")
    print(f"   Banks identified: {len(results_df[results_df['bank_identified'] != 'None'])}")
    print(f"   Success rate: {len(results_df[results_df['processing_status'] == 'Success'])}/{len(results_df)}")
    
    sentiment_dist = results_df['sentiment_label'].value_counts()
    print(f"   Sentiment distribution:")
    for sentiment, count in sentiment_dist.items():
        print(f"     {sentiment}: {count}")
    
    return results_df

def show_csv_schema():
    """Show the expected CSV schema"""
    
    print("\n📋 CSV OUTPUT SCHEMA")
    print("=" * 30)
    
    schema = {
        'Column': ['text', 'bank_identified', 'sentiment_label', 'sentiment_score', 
                  'financial_actions', 'companies_mentioned', 'organizations_found', 'processing_status'],
        'Type': ['string', 'string', 'string', 'float', 'string', 'string', 'string', 'string'],
        'Example': [
            'Goldman Sachs raises Apple target...',
            'Goldman Sachs',
            'Neutral',
            '0.0',
            'raises',
            'Apple',
            'Goldman Sachs, Apple',
            'Success'
        ]
    }
    
    schema_df = pd.DataFrame(schema)
    print(schema_df.to_string(index=False))

def compare_with_original():
    """Compare the simplified CSV output with the original complex output"""
    
    print(f"\n🔄 COMPARISON: SIMPLIFIED vs ORIGINAL OUTPUT")
    print("=" * 55)
    
    print("❌ ORIGINAL (Complex JSON-based):")
    print("   - Multiple separate JSON files")
    print("   - Nested data structures")
    print("   - Complex parsing required")
    print("   - 15-20 columns with technical metadata")
    print("   - Difficult to analyze in Excel/spreadsheet tools")
    
    print("\n✅ SIMPLIFIED (CSV-based):")
    print("   - Single CSV file")
    print("   - Flat structure, easy to read")
    print("   - Direct import to Excel/Google Sheets")
    print("   - 8 essential columns only")
    print("   - Ready for immediate analysis")
    
    print(f"\n💡 KEY BENEFITS:")
    print("   ✓ 60% fewer columns")
    print("   ✓ No JSON parsing needed")
    print("   ✓ Spreadsheet-compatible")
    print("   ✓ Focuses on actionable insights")
    print("   ✓ Faster processing and loading")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--demo":
            demo_csv_output()
        elif sys.argv[1] == "--schema":
            show_csv_schema()
        elif sys.argv[1] == "--compare":
            compare_with_original()
        elif sys.argv[1] == "--full":
            demo_csv_output()
            show_csv_schema() 
            compare_with_original()
        else:
            print("Usage:")
            print("  python nova_pro_demo_csv.py --demo     # Run demo with sample data")
            print("  python nova_pro_demo_csv.py --schema   # Show CSV schema")
            print("  python nova_pro_demo_csv.py --compare  # Compare with original")
            print("  python nova_pro_demo_csv.py --full     # Full demonstration")
    else:
        # Default: run full demonstration
        demo_csv_output()
        show_csv_schema()
        compare_with_original()
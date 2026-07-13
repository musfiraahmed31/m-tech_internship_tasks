import pandas as pd
from model import analyze_campaign_data

# Load dataset
df = pd.read_csv('data/kaggle_bank_marketing.csv')

# Target is 'y' (subscribed to deposit: yes/no)
target = 'y'

# Tactics/Features to analyze effectiveness
features = ['campaign', 'duration', 'poutcome', 'contact', 'previous']

# Run analysis
results = analyze_campaign_data(df, target, features)

print(results["report_text"])

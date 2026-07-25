import pandas as pd
import numpy as np
import os

def generate_synthetic_churn_data(filepath="data/churn_dataset.csv", num_samples=10000):
    np.random.seed(42)
    
    # Generate realistic-looking data
    tenure = np.random.randint(1, 73, size=num_samples)
    monthly_charges = np.random.uniform(18.0, 120.0, size=num_samples)
    
    # Contract type: Month-to-month, One year, Two year
    contract_types = ['Month-to-month', 'One year', 'Two year']
    contract = np.random.choice(contract_types, size=num_samples, p=[0.55, 0.2, 0.25])
    
    # Internet service: DSL, Fiber optic, No
    internet_services = ['DSL', 'Fiber optic', 'No']
    internet_service = np.random.choice(internet_services, size=num_samples, p=[0.35, 0.45, 0.2])
    
    # Partner: Yes, No
    partner = np.random.choice(['Yes', 'No'], size=num_samples)
    
    # Dependents: Yes, No
    dependents = np.random.choice(['Yes', 'No'], size=num_samples)
    
    # Total charges is approximately tenure * monthly_charges
    total_charges = tenure * monthly_charges + np.random.normal(0, 10, size=num_samples)
    total_charges = np.maximum(total_charges, monthly_charges) # Total charges can't be less than monthly
    
    # Determine churn probability based on features (synthetic relationship)
    # Higher churn if: low tenure, high monthly charge, month-to-month contract, fiber optic
    churn_prob = np.zeros(num_samples)
    
    churn_prob += np.where(tenure < 12, 0.3, 0.0)
    churn_prob += np.where(tenure > 60, -0.2, 0.0)
    
    churn_prob += np.where(monthly_charges > 70, 0.15, 0.0)
    
    churn_prob += np.where(contract == 'Month-to-month', 0.25, 0.0)
    churn_prob += np.where(contract == 'Two year', -0.2, 0.0)
    
    churn_prob += np.where(internet_service == 'Fiber optic', 0.1, 0.0)
    churn_prob += np.where(internet_service == 'No', -0.1, 0.0)
    
    # Baseline probability
    churn_prob += 0.1
    
    # Clip probabilities between 0.05 and 0.95
    churn_prob = np.clip(churn_prob, 0.05, 0.95)
    
    # Generate actual churn based on probability
    random_draw = np.random.random(size=num_samples)
    churn = np.where(random_draw < churn_prob, 'Yes', 'No')
    
    # Create DataFrame
    df = pd.DataFrame({
        'customerID': [f'{i:04d}-{np.random.randint(10000, 99999)}' for i in range(num_samples)],
        'gender': np.random.choice(['Male', 'Female'], size=num_samples),
        'Partner': partner,
        'Dependents': dependents,
        'tenure': tenure,
        'InternetService': internet_service,
        'Contract': contract,
        'MonthlyCharges': monthly_charges,
        'TotalCharges': total_charges,
        'Churn': churn
    })
    
    # Save to CSV
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Generated synthetic dataset with {num_samples} records at {filepath}")
    
    # Print some stats
    print("\nDataset Stats:")
    print(df['Churn'].value_counts(normalize=True))

if __name__ == "__main__":
    generate_synthetic_churn_data()

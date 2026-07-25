import xgboost as xgb
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score, confusion_matrix
import joblib
import sys
import os

# Adjust path so we can import from utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.preprocess import load_and_split_data

def train_and_evaluate():
    print("Loading and preprocessing data...")
    dataset_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'churn_dataset.csv')
    try:
        X_train, X_test, y_train, y_test, preprocessor = load_and_split_data(dataset_path)
    except FileNotFoundError:
        print("Dataset not found. Please run utils/data_generator.py first.")
        return
        
    print("Training XGBoost Model...")
    model = xgb.XGBClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5,
        random_state=42,
        use_label_encoder=False,
        eval_metric='logloss'
    )
    
    model.fit(X_train, y_train)
    
    print("Evaluating Model...")
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_prob)
    
    print("-" * 30)
    print("Model Evaluation Metrics:")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall:    {rec:.4f}")
    print(f"ROC-AUC:   {roc_auc:.4f}")
    print("-" * 30)
    
    # Save Model
    model_path = os.path.join(os.path.dirname(__file__), 'xgboost_model.joblib')
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    
    # Save Feature Importance Plot
    print("Generating feature importance plot...")
    plt.figure(figsize=(10, 6))
    xgb.plot_importance(model, max_num_features=10, importance_type='weight')
    plt.title("Top 10 Feature Importances (Weight)")
    plt.tight_layout()
    plot_path = os.path.join(os.path.dirname(__file__), 'feature_importance.png')
    plt.savefig(plot_path)
    print(f"Feature importance plot saved to {plot_path}")
    
if __name__ == "__main__":
    train_and_evaluate()

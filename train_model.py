"""
Optional ML Model Training for Smart Triage AI
Trains a Decision Tree classifier for validation purposes
Rule-based system is PRIMARY, ML is SECONDARY for validation only
"""

import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import joblib
import os
import matplotlib.pyplot as plt


class TriageModelTrainer:
    """
    Trains and evaluates a Decision Tree model for triage urgency classification
    Note: This model is for validation and comparison only.
    The PRIMARY decision driver is the rule-based engine in rules.py
    """
    
    def __init__(self, data_path):
        self.data_path = data_path
        self.model = None
        self.scaler = None
        self.feature_names = None
        self.class_names = ['Low', 'Medium', 'High']
    
    def load_data(self):
        """Load preprocessed triage dataset"""
        df = pd.read_csv(self.data_path)
        print(f"Dataset loaded: {df.shape}")
        print(f"Columns: {df.columns.tolist()}")
        return df
    
    def prepare_data(self, df):
        """Prepare features and labels"""
        # Separate features and target
        X = df.drop('Urgency', axis=1)
        y = df['Urgency']
        
        self.feature_names = X.columns.tolist()
        
        print(f"\nFeatures: {self.feature_names}")
        print(f"Target distribution:\n{y.value_counts()}")
        
        return X, y
    
    def train_model(self, X, y, test_size=0.3, random_state=42):
        """Train Decision Tree model"""
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        
        print(f"\nTraining set size: {X_train.shape[0]}")
        print(f"Test set size: {X_test.shape[0]}")
        
        # Train Decision Tree
        self.model = DecisionTreeClassifier(
            max_depth=5,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=random_state,
            class_weight='balanced'
        )
        
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        print(f"\n{'='*50}")
        print("MODEL PERFORMANCE METRICS")
        print(f"{'='*50}")
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1-Score:  {f1:.4f}")
        
        print(f"\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
        
        return self.model, X_train, X_test, y_train, y_test
    
    def save_model(self, model_path):
        """Save trained model"""
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump(self.model, model_path)
        print(f"\nModel saved to: {model_path}")
    
    def visualize_tree(self, output_path='model_tree.png'):
        """Create tree visualization"""
        if self.model is None:
            print("Model not trained yet")
            return
        plt.figure(figsize=(20, 10))
        plot_tree(
            self.model,
            feature_names=self.feature_names,
            class_names=self.class_names,
            filled=True,
            rounded=True,
            fontsize=10
        )
        plt.tight_layout()
        # Ensure the output directory exists
        out_dir = os.path.dirname(output_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)

        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Tree visualization saved to: {output_path}")
        plt.close()
    
    def get_feature_importance(self):
        """Get feature importance from trained model"""
        if self.model is None:
            print("Model not trained yet")
            return None
        
        importances = self.model.feature_importances_
        feature_importance_df = pd.DataFrame({
            'Feature': self.feature_names,
            'Importance': importances
        }).sort_values('Importance', ascending=False)
        
        print(f"\n{'='*50}")
        print("FEATURE IMPORTANCE")
        print(f"{'='*50}")
        print(feature_importance_df.to_string(index=False))
        
        return feature_importance_df
    
    def predict_sample(self, sample_dict):
        """Predict urgency for a sample"""
        if self.model is None:
            print("Model not trained yet")
            return None
        
        # Create feature array in correct order
        sample_array = [sample_dict.get(feature, 0) for feature in self.feature_names]
        sample_array = np.array(sample_array).reshape(1, -1)
        
        prediction = self.model.predict(sample_array)[0]
        probability = self.model.predict_proba(sample_array)[0]
        
        result = {
            'prediction': prediction,
            'probabilities': {
                self.class_names[i]: float(probability[i])
                for i in range(len(self.class_names))
            }
        }
        
        return result


def train_and_save_model(data_path, model_save_path='models/triage_model.pkl'):
    """
    Main training function
    """
    trainer = TriageModelTrainer(data_path)
    
    # Load and prepare data
    df = trainer.load_data()
    X, y = trainer.prepare_data(df)
    
    # Train model
    model, X_train, X_test, y_train, y_test = trainer.train_model(X, y)
    
    # Get feature importance
    trainer.get_feature_importance()
    
    # Save model
    trainer.save_model(model_save_path)
    
    # Visualize tree (optional)
    try:
        trainer.visualize_tree('static/model_tree.png')
    except ImportError:
        print("Matplotlib not available - skipping tree visualization")
    
    return trainer


if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(base_dir, 'datasets', 'triage_ready.csv')
    model_file = os.path.join(base_dir, 'models', 'triage_model.pkl')
    
    # Check if data file exists
    if not os.path.exists(data_file):
        print(f"Error: Data file not found at {data_file}")
        print("Please run preprocess_data.py first")
        exit(1)
    
    # Train and save model
    trainer = train_and_save_model(data_file, model_file)
    
    # Example prediction
    print(f"\n{'='*50}")
    print("EXAMPLE PREDICTION")
    print(f"{'='*50}")
    sample = {
        'Fever': 1,
        'Cough': 1,
        'Fatigue': 1,
        'Difficulty_Breathing': 0,
        'Age': 35,
        'Blood_Pressure': 1,
        'Cholesterol_Level': 0
    }
    
    result = trainer.predict_sample(sample)
    print(f"Sample: {sample}")
    print(f"Prediction: {result['prediction']}")
    print(f"Probabilities: {result['probabilities']}")

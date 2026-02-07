"""
Dataset Preprocessing Script for Smart Triage AI
Converts raw dataset to triage-ready dataset with urgency labels
"""

import pandas as pd
import os


def preprocess_dataset(input_path, output_path):
    """
    Preprocesses the raw dataset and creates urgency labels
    
    Rules for Urgency Classification:
    - High: Difficulty Breathing = Yes OR (Fever + Age > 45) OR Blood Pressure = High
    - Medium: Fever OR Fatigue present (and not High)
    - Low: Otherwise
    """
    
    # Load dataset
    df = pd.read_csv(input_path)
    
    print(f"Original dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Remove Disease and Outcome columns
    if 'Disease' in df.columns:
        df = df.drop('Disease', axis=1)
    if 'Outcome' in df.columns:
        df = df.drop('Outcome', axis=1)
    
    # Convert Yes/No to binary (1/0)
    symptom_columns = ['Fever', 'Cough', 'Fatigue', 'Difficulty_Breathing']
    for col in symptom_columns:
        if col in df.columns:
            df[col] = (df[col] == 'Yes').astype(int)
    
    # Convert Blood Pressure to numeric
    bp_mapping = {'Low': 0, 'Normal': 1, 'High': 2}
    if 'Blood_Pressure' in df.columns:
        df['Blood_Pressure'] = df['Blood_Pressure'].map(bp_mapping)
    
    # Convert Cholesterol to binary
    if 'Cholesterol_Level' in df.columns:
        df['Cholesterol_Level'] = (df['Cholesterol_Level'] == 'High').astype(int)
    
    # Encode Gender to numeric (M->0, F->1)
    if 'Gender' in df.columns:
        gender_mapping = {'M': 0, 'F': 1}
        df['Gender'] = df['Gender'].map(gender_mapping).fillna(0).astype(int)
    # Create Urgency label based on rules
    urgency = []
    for idx, row in df.iterrows():
        # High urgency conditions
        if (row['Difficulty_Breathing'] == 1 or 
            (row['Fever'] == 1 and row['Age'] > 45) or 
            row['Blood_Pressure'] == 2):  # 2 = High
            urgency.append('High')
        # Medium urgency conditions
        elif row['Fever'] == 1 or row['Fatigue'] == 1:
            urgency.append('Medium')
        # Low urgency
        else:
            urgency.append('Low')
    
    df['Urgency'] = urgency
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save processed dataset
    df.to_csv(output_path, index=False)
    
    print(f"\nProcessed dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nUrgency distribution:")
    print(df['Urgency'].value_counts())
    print(f"\nDataset saved to: {output_path}")
    
    return df


if __name__ == "__main__":
    # Define paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(base_dir, 'datasets', 'original_dataset.csv')
    output_file = os.path.join(base_dir, 'datasets', 'triage_ready.csv')
    
    # Preprocess dataset
    preprocess_dataset(input_file, output_file)

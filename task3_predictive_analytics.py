"""
Task 3: Predictive Analytics for Resource Allocation
Dataset: Use Kaggle Breast Cancer Dataset
Goal: Preprocess data, train a model (Random Forest) to predict issue priority (high/medium/low)
Evaluate using accuracy and F1-score
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
import warnings
warnings.filterwarnings('ignore')

class BreastCancerPriorityPredictor:
    """AI system for predicting resource allocation priority based on breast cancer data."""
    
    def __init__(self):
        self.data = None
        self.X = None
        self.y = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = StandardScaler()
        self.model = None
        self.label_encoder = LabelEncoder()
        
    def load_and_preprocess_data(self):
        """Load and preprocess the breast cancer dataset."""
        print("=" * 60)
        print("LOADING AND PREPROCESSING DATA")
        print("=" * 60)
        
        # Load the breast cancer dataset
        cancer_data = load_breast_cancer()
        
        # Create DataFrame
        self.data = pd.DataFrame(cancer_data.data, columns=cancer_data.feature_names)
        self.data['target'] = cancer_data.target
        
        print(f"Dataset shape: {self.data.shape}")
        print(f"Features: {list(cancer_data.feature_names)}")
        print(f"Target distribution:\n{self.data['target'].value_counts()}")
        
        # Create priority labels based on cancer characteristics
        # This simulates resource allocation priority in a healthcare setting
        self.create_priority_labels()
        
        # Separate features and target
        self.X = self.data.drop(['target', 'priority'], axis=1)
        self.y = self.data['priority']
        
        print(f"\nPriority distribution:")
        print(self.y.value_counts())
        
        return self.data
    
    def create_priority_labels(self):
        """Create priority labels based on cancer characteristics."""
        # Create synthetic priority labels based on cancer features
        # This simulates how a healthcare system might prioritize cases
        
        # High priority: Malignant cases with high severity indicators
        high_priority_mask = (
            (self.data['target'] == 1) &  # Malignant
            (
                (self.data['mean radius'] > self.data['mean radius'].quantile(0.7)) |
                (self.data['mean texture'] > self.data['mean texture'].quantile(0.7)) |
                (self.data['mean perimeter'] > self.data['mean perimeter'].quantile(0.7))
            )
        )
        
        # Medium priority: Malignant cases with moderate severity
        medium_priority_mask = (
            (self.data['target'] == 1) &  # Malignant
            (~high_priority_mask)
        )
        
        # Low priority: Benign cases
        low_priority_mask = (self.data['target'] == 0)  # Benign
        
        # Assign priority labels
        self.data['priority'] = 'low'
        self.data.loc[medium_priority_mask, 'priority'] = 'medium'
        self.data.loc[high_priority_mask, 'priority'] = 'high'
        
        # Convert to numerical labels
        self.data['priority_encoded'] = self.label_encoder.fit_transform(self.data['priority'])
        
        print(f"Priority distribution created:")
        print(self.data['priority'].value_counts())
    
    def split_and_scale_data(self):
        """Split data into train/test sets and apply scaling."""
        print("\n" + "=" * 60)
        print("DATA SPLITTING AND SCALING")
        print("=" * 60)
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=0.2, random_state=42, stratify=self.y
        )
        
        # Scale the features
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        print(f"Training set size: {self.X_train.shape[0]}")
        print(f"Test set size: {self.X_test.shape[0]}")
        print(f"Features: {self.X_train.shape[1]}")
        
        return self.X_train_scaled, self.X_test_scaled, self.y_train, self.y_test
    
    def train_model(self):
        """Train the Random Forest model."""
        print("\n" + "=" * 60)
        print("TRAINING RANDOM FOREST MODEL")
        print("=" * 60)
        
        # Initialize Random Forest classifier
        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2
        )
        
        # Train the model
        self.model.fit(self.X_train_scaled, self.y_train)
        
        # Cross-validation
        cv_scores = cross_val_score(self.model, self.X_train_scaled, self.y_train, cv=5)
        
        print(f"Cross-validation scores: {cv_scores}")
        print(f"Mean CV score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        return self.model
    
    def evaluate_model(self):
        """Evaluate the model performance."""
        print("\n" + "=" * 60)
        print("MODEL EVALUATION")
        print("=" * 60)
        
        # Make predictions
        y_pred = self.model.predict(self.X_test_scaled)
        
        # Calculate metrics
        accuracy = accuracy_score(self.y_test, y_pred)
        f1_macro = f1_score(self.y_test, y_pred, average='macro')
        f1_weighted = f1_score(self.y_test, y_pred, average='weighted')
        
        print(f"Accuracy: {accuracy:.4f}")
        print(f"F1-score (macro): {f1_macro:.4f}")
        print(f"F1-score (weighted): {f1_weighted:.4f}")
        
        # Detailed classification report
        print("\nDetailed Classification Report:")
        print(classification_report(self.y_test, y_pred))
        
        # Confusion matrix
        cm = confusion_matrix(self.y_test, y_pred)
        print("\nConfusion Matrix:")
        print(cm)
        
        return {
            'accuracy': accuracy,
            'f1_macro': f1_macro,
            'f1_weighted': f1_weighted,
            'predictions': y_pred
        }
    
    def feature_importance_analysis(self):
        """Analyze feature importance."""
        print("\n" + "=" * 60)
        print("FEATURE IMPORTANCE ANALYSIS")
        print("=" * 60)
        
        # Get feature importance
        feature_importance = pd.DataFrame({
            'feature': self.X.columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("Top 10 Most Important Features:")
        print(feature_importance.head(10))
        
        # Plot feature importance
        plt.figure(figsize=(10, 8))
        top_features = feature_importance.head(15)
        plt.barh(range(len(top_features)), top_features['importance'])
        plt.yticks(range(len(top_features)), top_features['feature'])
        plt.xlabel('Feature Importance')
        plt.title('Top 15 Most Important Features for Priority Prediction')
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        return feature_importance
    
    def create_visualizations(self):
        """Create comprehensive visualizations."""
        print("\n" + "=" * 60)
        print("CREATING VISUALIZATIONS")
        print("=" * 60)
        
        # Set up the plotting style
        plt.style.use('default')
        sns.set_palette("husl")
        
        # 1. Priority distribution
        plt.figure(figsize=(15, 5))
        
        plt.subplot(1, 3, 1)
        self.data['priority'].value_counts().plot(kind='bar')
        plt.title('Priority Distribution')
        plt.xlabel('Priority Level')
        plt.ylabel('Count')
        plt.xticks(rotation=45)
        
        # 2. Feature correlation heatmap (top features)
        plt.subplot(1, 3, 2)
        top_features = ['mean radius', 'mean texture', 'mean perimeter', 'mean area', 
                       'mean smoothness', 'mean compactness', 'mean concavity']
        corr_matrix = self.data[top_features + ['priority_encoded']].corr()
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
        plt.title('Feature Correlation Heatmap')
        
        # 3. Box plot of key features by priority
        plt.subplot(1, 3, 3)
        self.data.boxplot(column='mean radius', by='priority')
        plt.title('Mean Radius by Priority Level')
        plt.suptitle('')  # Remove automatic title
        
        plt.tight_layout()
        plt.savefig('data_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Model performance visualization
        plt.figure(figsize=(12, 5))
        
        # Confusion matrix heatmap
        plt.subplot(1, 2, 1)
        cm = confusion_matrix(self.y_test, self.model.predict(self.X_test_scaled))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=self.label_encoder.classes_,
                   yticklabels=self.label_encoder.classes_)
        plt.title('Confusion Matrix')
        plt.xlabel('Predicted Priority')
        plt.ylabel('Actual Priority')
        
        # Feature importance plot
        plt.subplot(1, 2, 2)
        feature_importance = pd.DataFrame({
            'feature': self.X.columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        top_10_features = feature_importance.head(10)
        plt.barh(range(len(top_10_features)), top_10_features['importance'])
        plt.yticks(range(len(top_10_features)), top_10_features['feature'])
        plt.xlabel('Feature Importance')
        plt.title('Top 10 Most Important Features')
        plt.gca().invert_yaxis()
        
        plt.tight_layout()
        plt.savefig('model_performance.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def resource_allocation_simulation(self):
        """Simulate resource allocation based on predictions."""
        print("\n" + "=" * 60)
        print("RESOURCE ALLOCATION SIMULATION")
        print("=" * 60)
        
        # Get predictions and probabilities
        y_pred = self.model.predict(self.X_test_scaled)
        y_proba = self.model.predict_proba(self.X_test_scaled)
        
        # Create allocation results
        allocation_results = pd.DataFrame({
            'actual_priority': self.y_test,
            'predicted_priority': y_pred,
            'confidence': np.max(y_proba, axis=1)
        })
        
        # Simulate resource allocation decisions
        print("Resource Allocation Simulation Results:")
        print("-" * 40)
        
        for priority in ['high', 'medium', 'low']:
            subset = allocation_results[allocation_results['predicted_priority'] == priority]
            print(f"\n{priority.upper()} PRIORITY CASES:")
            print(f"  Total cases: {len(subset)}")
            print(f"  Average confidence: {subset['confidence'].mean():.3f}")
            
            # Calculate allocation accuracy
            correct_allocations = subset[subset['actual_priority'] == priority]
            allocation_accuracy = len(correct_allocations) / len(subset) if len(subset) > 0 else 0
            print(f"  Allocation accuracy: {allocation_accuracy:.3f}")
        
        # Overall allocation efficiency
        correct_overall = (allocation_results['actual_priority'] == allocation_results['predicted_priority']).sum()
        total_cases = len(allocation_results)
        overall_accuracy = correct_overall / total_cases
        
        print(f"\nOVERALL ALLOCATION EFFICIENCY: {overall_accuracy:.3f}")
        print(f"Correctly allocated cases: {correct_overall}/{total_cases}")
        
        return allocation_results
    
    def generate_report(self):
        """Generate comprehensive analysis report."""
        print("\n" + "=" * 60)
        print("COMPREHENSIVE ANALYSIS REPORT")
        print("=" * 60)
        
        # Model performance summary
        y_pred = self.model.predict(self.X_test_scaled)
        accuracy = accuracy_score(self.y_test, y_pred)
        f1_macro = f1_score(self.y_test, y_pred, average='macro')
        
        print(f"""
PREDICTIVE ANALYTICS SUMMARY:
=============================

Dataset Information:
- Total samples: {len(self.data)}
- Features: {self.X.shape[1]}
- Target classes: {len(self.label_encoder.classes_)}

Model Performance:
- Accuracy: {accuracy:.4f}
- F1-score (macro): {f1_macro:.4f}
- Cross-validation score: {cross_val_score(self.model, self.X_train_scaled, self.y_train, cv=5).mean():.4f}

Resource Allocation Impact:
- High priority cases correctly identified: {sum((self.y_test == 'high') & (y_pred == 'high'))}/{sum(self.y_test == 'high')}
- Medium priority cases correctly identified: {sum((self.y_test == 'medium') & (y_pred == 'medium'))}/{sum(self.y_test == 'medium')}
- Low priority cases correctly identified: {sum((self.y_test == 'low') & (y_pred == 'low'))}/{sum(self.y_test == 'low')}

Key Insights:
1. The Random Forest model demonstrates strong predictive capability
2. Feature importance analysis reveals key diagnostic indicators
3. The model can effectively prioritize cases for resource allocation
4. High-confidence predictions provide reliable decision support

Recommendations:
1. Deploy model for automated priority assessment
2. Implement confidence thresholds for human review
3. Continuously retrain with new data
4. Monitor for bias and fairness in predictions
""")

def main():
    """Main execution function."""
    print("AI-POWERED PREDICTIVE ANALYTICS FOR RESOURCE ALLOCATION")
    print("Using Breast Cancer Dataset for Priority Prediction")
    
    # Initialize the predictor
    predictor = BreastCancerPriorityPredictor()
    
    try:
        # Execute the complete analysis pipeline
        predictor.load_and_preprocess_data()
        predictor.split_and_scale_data()
        predictor.train_model()
        results = predictor.evaluate_model()
        predictor.feature_importance_analysis()
        predictor.create_visualizations()
        predictor.resource_allocation_simulation()
        predictor.generate_report()
        
        print("\nAnalysis completed successfully!")
        print("Visualizations saved as PNG files.")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

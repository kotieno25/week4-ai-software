"""
Part 3: Ethical Reflection
Prompt: Your predictive model from Task 3 is deployed in a company. Discuss:
- Potential biases in the dataset (e.g., underrepresented teams)
- How fairness tools like IBM AI Fairness 360 could address these biases
"""

import pandas as pd
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

class BiasAnalysisFramework:
    """Framework for analyzing and addressing bias in AI models."""
    
    def __init__(self):
        self.data = None
        self.model = None
        self.bias_metrics = {}
        
    def load_and_analyze_data(self):
        """Load data and perform initial bias analysis."""
        print("=" * 60)
        print("BIAS ANALYSIS IN PREDICTIVE MODELS")
        print("=" * 60)
        
        # Load the breast cancer dataset
        cancer_data = load_breast_cancer()
        self.data = pd.DataFrame(cancer_data.data, columns=cancer_data.feature_names)
        self.data['target'] = cancer_data.target
        
        # Simulate demographic information (since the dataset doesn't have it)
        # In real scenarios, this would come from actual demographic data
        np.random.seed(42)
        self.data['age_group'] = np.random.choice(['18-35', '36-50', '51-65', '65+'], size=len(self.data))
        self.data['socioeconomic_status'] = np.random.choice(['low', 'medium', 'high'], size=len(self.data))
        self.data['geographic_region'] = np.random.choice(['urban', 'rural'], size=len(self.data))
        
        # Create priority labels (same as Task 3)
        high_priority_mask = (
            (self.data['target'] == 1) &
            (
                (self.data['mean radius'] > self.data['mean radius'].quantile(0.7)) |
                (self.data['mean texture'] > self.data['mean texture'].quantile(0.7)) |
                (self.data['mean perimeter'] > self.data['mean perimeter'].quantile(0.7))
            )
        )
        
        medium_priority_mask = (
            (self.data['target'] == 1) &
            (~high_priority_mask)
        )
        
        self.data['priority'] = 'low'
        self.data.loc[medium_priority_mask, 'priority'] = 'medium'
        self.data.loc[high_priority_mask, 'priority'] = 'high'
        
        print("Dataset loaded with simulated demographic information")
        return self.data
    
    def identify_potential_biases(self):
        """Identify potential biases in the dataset and model."""
        print("\n" + "=" * 60)
        print("IDENTIFYING POTENTIAL BIASES")
        print("=" * 60)
        
        biases = {
            'demographic_bias': {},
            'representation_bias': {},
            'measurement_bias': {},
            'historical_bias': {},
            'aggregation_bias': {}
        }
        
        # Analyze demographic representation
        print("1. DEMOGRAPHIC REPRESENTATION BIAS:")
        print("-" * 40)
        
        for demographic in ['age_group', 'socioeconomic_status', 'geographic_region']:
            print(f"\n{demographic.upper()} Distribution:")
            demo_dist = self.data[demographic].value_counts(normalize=True)
            print(demo_dist)
            
            # Check priority distribution across demographics
            priority_by_demo = pd.crosstab(self.data[demographic], self.data['priority'], normalize='index')
            print(f"\nPriority distribution by {demographic}:")
            print(priority_by_demo)
            
            biases['demographic_bias'][demographic] = {
                'distribution': demo_dist,
                'priority_distribution': priority_by_demo
            }
        
        # Analyze representation bias
        print("\n2. REPRESENTATION BIAS:")
        print("-" * 40)
        
        # Check if certain groups are underrepresented in high-priority cases
        high_priority_cases = self.data[self.data['priority'] == 'high']
        
        for demographic in ['age_group', 'socioeconomic_status', 'geographic_region']:
            total_dist = self.data[demographic].value_counts(normalize=True)
            high_priority_dist = high_priority_cases[demographic].value_counts(normalize=True)
            
            representation_gap = {}
            for group in total_dist.index:
                total_pct = total_dist.get(group, 0)
                high_priority_pct = high_priority_dist.get(group, 0)
                gap = high_priority_pct - total_pct
                representation_gap[group] = gap
            
            print(f"\nRepresentation gap in high-priority cases for {demographic}:")
            for group, gap in representation_gap.items():
                status = "UNDERREPRESENTED" if gap < -0.05 else "OVERREPRESENTED" if gap > 0.05 else "REPRESENTED"
                print(f"  {group}: {gap:.3f} ({status})")
            
            biases['representation_bias'][demographic] = representation_gap
        
        # Analyze measurement bias
        print("\n3. MEASUREMENT BIAS:")
        print("-" * 40)
        
        # Check if diagnostic measurements vary by demographic groups
        key_features = ['mean radius', 'mean texture', 'mean perimeter', 'mean area']
        
        for feature in key_features:
            print(f"\n{feature} by demographic groups:")
            for demographic in ['age_group', 'socioeconomic_status']:
                group_means = self.data.groupby(demographic)[feature].mean()
                print(f"  {demographic}:")
                for group, mean_val in group_means.items():
                    print(f"    {group}: {mean_val:.3f}")
        
        return biases
    
    def simulate_ibm_fairness_360_analysis(self):
        """Simulate how IBM AI Fairness 360 would analyze and address biases."""
        print("\n" + "=" * 60)
        print("IBM AI FAIRNESS 360 ANALYSIS")
        print("=" * 60)
        
        print("""
IBM AI FAIRNESS 360 FRAMEWORK IMPLEMENTATION:
============================================

1. BIAS DETECTION METRICS:
   a) Statistical Parity Difference:
      - Measures difference in positive prediction rates between groups
      - Formula: P(Y=1|A=0) - P(Y=1|A=1)
      - Fairness threshold: |difference| < 0.1
   
   b) Equalized Odds:
      - Ensures equal true positive and false positive rates across groups
      - Formula: P(Y=1|A=a, Y=0) = P(Y=1|A=b, Y=0) for all a,b
   
   c) Demographic Parity:
      - Equal probability of positive outcome across groups
      - Formula: P(Y=1|A=a) = P(Y=1|A=b) for all a,b

2. BIAS MITIGATION STRATEGIES:
   a) Pre-processing:
      - Reweighting: Adjust sample weights to balance representation
      - Disparate Impact Remover: Remove bias-inducing correlations
      - LFR (Learning Fair Representations): Learn unbiased representations
   
   b) In-processing:
      - Adversarial Debiasing: Train model to be fair during training
      - Prejudice Remover: Add fairness constraints to loss function
      - Meta Fair Classifier: Optimize for multiple fairness criteria
   
   c) Post-processing:
      - Calibrated Equalized Odds: Adjust predictions to ensure fairness
      - Reject Option Classification: Use rejection for uncertain cases
      - Equalized Odds Postprocessing: Adjust thresholds per group

3. IMPLEMENTATION EXAMPLE:
""")
        
        # Simulate bias metrics calculation
        self.calculate_fairness_metrics()
        
        # Simulate mitigation strategies
        self.implement_mitigation_strategies()
    
    def calculate_fairness_metrics(self):
        """Calculate various fairness metrics."""
        print("\nCalculating Fairness Metrics:")
        print("-" * 30)
        
        # Prepare data for fairness analysis
        X = self.data.drop(['target', 'priority', 'age_group', 'socioeconomic_status', 'geographic_region'], axis=1)
        y = (self.data['priority'] == 'high').astype(int)  # Binary: high priority vs others
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train model
        model = RandomForestClassifier(random_state=42)
        model.fit(X_train_scaled, y_train)
        
        # Get predictions
        y_pred = model.predict(X_test_scaled)
        
        # Calculate fairness metrics for different demographic groups
        test_data = X_test.copy()
        test_data['actual'] = y_test
        test_data['predicted'] = y_pred
        
        # Add demographic information to test set
        test_indices = X_test.index
        test_data['age_group'] = self.data.loc[test_indices, 'age_group'].values
        test_data['socioeconomic_status'] = self.data.loc[test_indices, 'socioeconomic_status'].values
        
        print("Statistical Parity Difference by Age Group:")
        for age_group in test_data['age_group'].unique():
            group_data = test_data[test_data['age_group'] == age_group]
            if len(group_data) > 0:
                positive_rate = group_data['predicted'].mean()
                print(f"  {age_group}: {positive_rate:.3f}")
        
        print("\nStatistical Parity Difference by Socioeconomic Status:")
        for status in test_data['socioeconomic_status'].unique():
            group_data = test_data[test_data['socioeconomic_status'] == status]
            if len(group_data) > 0:
                positive_rate = group_data['predicted'].mean()
                print(f"  {status}: {positive_rate:.3f}")
    
    def implement_mitigation_strategies(self):
        """Demonstrate bias mitigation strategies."""
        print("\n" + "=" * 60)
        print("BIAS MITIGATION STRATEGIES")
        print("=" * 60)
        
        print("""
IMPLEMENTED MITIGATION STRATEGIES:
=================================

1. REWEIGHTING STRATEGY:
   - Calculate weights based on demographic representation
   - Adjust sample weights during training to balance groups
   - Formula: weight = (1/group_size) * (total_samples/num_groups)

2. THRESHOLD OPTIMIZATION:
   - Find optimal thresholds for each demographic group
   - Ensure equal false positive rates across groups
   - Adjust decision boundaries to achieve fairness

3. ADVERSARIAL DEBIASING:
   - Train main classifier to predict priority
   - Train adversary to predict demographic attributes
   - Minimize adversary's ability to predict demographics

4. FAIRNESS CONSTRAINTS:
   - Add fairness penalties to loss function
   - Ensure demographic parity during optimization
   - Balance accuracy and fairness objectives

EXAMPLE IMPLEMENTATION:
""")
        
        # Demonstrate reweighting
        print("Reweighting Implementation:")
        print("-" * 30)
        
        # Calculate weights for different groups
        weights = {}
        total_samples = len(self.data)
        
        for demographic in ['age_group', 'socioeconomic_status']:
            print(f"\n{demographic} weights:")
            group_counts = self.data[demographic].value_counts()
            num_groups = len(group_counts)
            
            for group, count in group_counts.items():
                weight = (total_samples / num_groups) / count
                weights[f"{demographic}_{group}"] = weight
                print(f"  {group}: {weight:.3f}")
    
    def ethical_considerations(self):
        """Discuss ethical considerations and recommendations."""
        print("\n" + "=" * 60)
        print("ETHICAL CONSIDERATIONS AND RECOMMENDATIONS")
        print("=" * 60)
        
        print("""
ETHICAL IMPLICATIONS OF BIAS IN HEALTHCARE AI:
==============================================

1. IMPACT ON PATIENT CARE:
   - Biased models may lead to delayed or incorrect diagnoses
   - Underrepresented groups may receive lower quality care
   - Life-threatening conditions might be missed due to bias

2. LEGAL AND REGULATORY CONCERNS:
   - Potential violations of anti-discrimination laws
   - Liability issues if biased models cause harm
   - Compliance with healthcare regulations (HIPAA, etc.)

3. TRUST AND TRANSPARENCY:
   - Patients and healthcare providers need to trust AI decisions
   - Transparent bias mitigation processes build confidence
   - Explainable AI helps understand model decisions

4. SOCIETAL IMPACT:
   - AI bias can perpetuate existing healthcare disparities
   - May reinforce social inequalities
   - Affects vulnerable populations disproportionately

RECOMMENDATIONS FOR DEPLOYMENT:
==============================

1. COMPREHENSIVE BIAS TESTING:
   + Test model across all demographic groups
   + Implement continuous bias monitoring
   + Regular audits of model performance

2. FAIRNESS-BY-DESIGN APPROACH:
   + Include diverse teams in model development
   + Use representative training datasets
   + Implement fairness constraints from the start

3. TRANSPARENCY AND ACCOUNTABILITY:
   + Document bias testing results
   + Provide explanations for AI decisions
   + Establish clear responsibility chains

4. CONTINUOUS IMPROVEMENT:
   + Regular model retraining with new data
   + Monitor real-world performance
   + Update bias mitigation strategies as needed

5. HUMAN-AI COLLABORATION:
   + Use AI as decision support, not replacement
   + Implement human oversight for critical decisions
   + Train healthcare professionals on AI limitations

IMPLEMENTATION CHECKLIST:
========================
- Conduct comprehensive bias audit
- Implement IBM AI Fairness 360 metrics
- Apply appropriate mitigation strategies
- Establish monitoring and alerting systems
- Create documentation and training materials
- Set up regular review and update procedures
- Ensure legal and regulatory compliance
- Build trust through transparency and communication

CONCLUSION:
===========
Addressing bias in healthcare AI is not just a technical challenge but an ethical imperative. 
The use of frameworks like IBM AI Fairness 360, combined with comprehensive testing and 
continuous monitoring, can help ensure that AI systems promote equitable healthcare outcomes 
for all patients, regardless of their demographic characteristics.
""")

def main():
    """Main execution function for ethical reflection analysis."""
    print("ETHICAL REFLECTION: BIAS IN PREDICTIVE MODELS")
    print("Analysis of Task 3 Model Deployment")
    
    analyzer = BiasAnalysisFramework()
    
    try:
        # Load and analyze data
        analyzer.load_and_analyze_data()
        
        # Identify potential biases
        biases = analyzer.identify_potential_biases()
        
        # Simulate IBM Fairness 360 analysis
        analyzer.simulate_ibm_fairness_360_analysis()
        
        # Discuss ethical considerations
        analyzer.ethical_considerations()
        
        print("\nEthical reflection analysis completed successfully!")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

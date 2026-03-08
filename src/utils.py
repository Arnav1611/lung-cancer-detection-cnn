import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, roc_curve, auc
from sklearn.preprocessing import label_binarize

def plot_training_history(history, save_path=None):
    """Plot training history for both outputs"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Cancer detection accuracy
    axes[0, 0].plot(history.history['cancer_detection_accuracy'], label='Train')
    axes[0, 0].plot(history.history['val_cancer_detection_accuracy'], label='Validation')
    axes[0, 0].set_title('Cancer Detection Accuracy')
    axes[0, 0].set_xlabel('Epoch')
    axes[0, 0].set_ylabel('Accuracy')
    axes[0, 0].legend()
    axes[0, 0].grid(True)
    
    # Cancer detection loss
    axes[0, 1].plot(history.history['cancer_detection_loss'], label='Train')
    axes[0, 1].plot(history.history['val_cancer_detection_loss'], label='Validation')
    axes[0, 1].set_title('Cancer Detection Loss')
    axes[0, 1].set_xlabel('Epoch')
    axes[0, 1].set_ylabel('Loss')
    axes[0, 1].legend()
    axes[0, 1].grid(True)
    
    # Stage prediction accuracy
    axes[1, 0].plot(history.history['stage_prediction_accuracy'], label='Train')
    axes[1, 0].plot(history.history['val_stage_prediction_accuracy'], label='Validation')
    axes[1, 0].set_title('Stage Prediction Accuracy')
    axes[1, 0].set_xlabel('Epoch')
    axes[1, 0].set_ylabel('Accuracy')
    axes[1, 0].legend()
    axes[1, 0].grid(True)
    
    # Stage prediction loss
    axes[1, 1].plot(history.history['stage_prediction_loss'], label='Train')
    axes[1, 1].plot(history.history['val_stage_prediction_loss'], label='Validation')
    axes[1, 1].set_title('Stage Prediction Loss')
    axes[1, 1].set_xlabel('Epoch')
    axes[1, 1].set_ylabel('Loss')
    axes[1, 1].legend()
    axes[1, 1].grid(True)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def evaluate_model(model, X_test, y_test, s_test, save_path=None):
    """Evaluate model and generate comprehensive metrics"""
    cancer_pred, stage_pred = model.predict(X_test)
    
    cancer_pred_classes = np.argmax(cancer_pred, axis=1)
    stage_pred_classes = np.argmax(stage_pred, axis=1)
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Cancer detection confusion matrix
    cm_cancer = confusion_matrix(y_test, cancer_pred_classes)
    sns.heatmap(cm_cancer, annot=True, fmt='d', cmap='Blues', ax=axes[0, 0])
    axes[0, 0].set_title('Cancer Detection Confusion Matrix')
    axes[0, 0].set_xlabel('Predicted')
    axes[0, 0].set_ylabel('Actual')
    
    # Stage prediction confusion matrix
    cm_stage = confusion_matrix(s_test, stage_pred_classes)
    sns.heatmap(cm_stage, annot=True, fmt='d', cmap='Greens', ax=axes[0, 1])
    axes[0, 1].set_title('Stage Prediction Confusion Matrix')
    axes[0, 1].set_xlabel('Predicted')
    axes[0, 1].set_ylabel('Actual')
    
    # Cancer detection ROC curve
    y_test_bin = label_binarize(y_test, classes=[0, 1])
    fpr, tpr, _ = roc_curve(y_test_bin, cancer_pred[:, 1])
    roc_auc = auc(fpr, tpr)
    axes[1, 0].plot(fpr, tpr, label=f'ROC curve (AUC = {roc_auc:.2f})')
    axes[1, 0].plot([0, 1], [0, 1], 'k--')
    axes[1, 0].set_title('Cancer Detection ROC Curve')
    axes[1, 0].set_xlabel('False Positive Rate')
    axes[1, 0].set_ylabel('True Positive Rate')
    axes[1, 0].legend()
    axes[1, 0].grid(True)
    
    # Classification reports
    cancer_report = classification_report(y_test, cancer_pred_classes, 
                                         target_names=['Normal', 'Cancer'])
    stage_report = classification_report(s_test, stage_pred_classes,
                                        target_names=['No Cancer', 'Stage I', 'Stage II-III', 'Stage III-IV'])
    
    axes[1, 1].axis('off')
    report_text = f"Cancer Detection Report:\n{cancer_report}\n\nStage Prediction Report:\n{stage_report}"
    axes[1, 1].text(0.1, 0.5, report_text, fontsize=8, family='monospace', verticalalignment='center')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\nCancer Detection Classification Report:")
    print(cancer_report)
    print("\nStage Prediction Classification Report:")
    print(stage_report)

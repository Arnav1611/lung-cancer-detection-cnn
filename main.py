import argparse
import os
import json
from src.train import Trainer
from src.predict import Predictor

def main():
    parser = argparse.ArgumentParser(description='Lung Cancer Detection and Staging')
    parser.add_argument('--mode', type=str, required=True, choices=['train', 'predict'],
                       help='Mode: train or predict')
    parser.add_argument('--data_dir', type=str, default='data/lung_colon_image_set/lung_image_sets',
                       help='Path to dataset directory')
    parser.add_argument('--model_dir', type=str, default='models',
                       help='Directory to save/load models')
    parser.add_argument('--model_path', type=str, default='models/best_model.h5',
                       help='Path to trained model for prediction')
    parser.add_argument('--image_path', type=str,
                       help='Path to image for prediction')
    parser.add_argument('--epochs', type=int, default=50,
                       help='Number of training epochs')
    parser.add_argument('--batch_size', type=int, default=32,
                       help='Batch size for training')
    parser.add_argument('--use_transfer_learning', action='store_true',
                       help='Use transfer learning with ResNet50')
    
    args = parser.parse_args()
    
    if args.mode == 'train':
        print("=" * 50)
        print("LUNG CANCER DETECTION AND STAGING - TRAINING MODE")
        print("=" * 50)
        
        if not os.path.exists(args.data_dir):
            print(f"Error: Data directory '{args.data_dir}' not found!")
            print("\nPlease download the dataset from Kaggle:")
            print("https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images")
            print("\nExtract it and place in the 'data/' directory")
            return
        
        trainer = Trainer(
            data_dir=args.data_dir,
            model_dir=args.model_dir,
            use_transfer_learning=args.use_transfer_learning
        )
        
        model, history = trainer.train(
            epochs=args.epochs,
            batch_size=args.batch_size
        )
        
        print("\n" + "=" * 50)
        print("Training completed successfully!")
        print(f"Models saved in: {args.model_dir}")
        print("=" * 50)
        
    elif args.mode == 'predict':
        print("=" * 50)
        print("LUNG CANCER DETECTION AND STAGING - PREDICTION MODE")
        print("=" * 50)
        
        if not args.image_path:
            print("Error: --image_path is required for prediction mode")
            return
        
        if not os.path.exists(args.model_path):
            print(f"Error: Model file '{args.model_path}' not found!")
            print("Please train the model first using: python main.py --mode train")
            return
        
        if not os.path.exists(args.image_path):
            print(f"Error: Image file '{args.image_path}' not found!")
            return
        
        predictor = Predictor(args.model_path)
        result = predictor.predict(args.image_path)
        
        print("\n" + "=" * 50)
        print("PREDICTION RESULTS")
        print("=" * 50)
        print(f"\nImage: {args.image_path}")
        print(f"\nCancer Detection: {result['cancer_detection']['class']}")
        print(f"Confidence: {result['cancer_detection']['confidence']:.2%}")
        print("\nProbabilities:")
        for cls, prob in result['cancer_detection']['probabilities'].items():
            print(f"  {cls}: {prob:.2%}")
        
        print(f"\nStage Prediction: {result['stage_prediction']['class']}")
        print(f"Confidence: {result['stage_prediction']['confidence']:.2%}")
        print("\nProbabilities:")
        for cls, prob in result['stage_prediction']['probabilities'].items():
            print(f"  {cls}: {prob:.2%}")
        
        print("\n" + "=" * 50)
        
        # Save results to JSON
        output_file = args.image_path.replace(os.path.splitext(args.image_path)[1], '_prediction.json')
        with open(output_file, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\nResults saved to: {output_file}")

if __name__ == '__main__':
    main()

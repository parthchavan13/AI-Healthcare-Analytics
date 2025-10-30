from data_processing.clean_data import preprocess_data
from model_training.train import train_model
from dashboard.app import run_dashboard

if __name__ == "__main__":
    print("🚀 Starting AI Healthcare Analytics System...")
    preprocess_data()
    model = train_model()
    run_dashboard(model)

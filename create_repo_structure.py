import os
import subprocess
from textwrap import dedent

# ====================================
# CONFIGURATION
# ====================================
project_name = "AI_Healthcare_Analytics"

structure = {
    "data": ["raw", "processed", "external"],
    "notebooks": ["EDA", "modeling", "visualization"],
    "src": ["data_processing", "model_training", "evaluation", "dashboard"],
    "tests": [],
    "reports": ["figures", "results"],
}

base_files = ["README.md", "requirements.txt", ".gitignore", "setup.py"]


# ====================================
# HELPER FUNCTIONS
# ====================================
def make_dir(path):
    os.makedirs(path, exist_ok=True)


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(dedent(content).strip() + "\n")


def create_structure(base, structure):
    make_dir(base)
    for folder, subfolders in structure.items():
        folder_path = os.path.join(base, folder)
        make_dir(folder_path)
        for sub in subfolders:
            make_dir(os.path.join(folder_path, sub))


def create_base_files(base):
    # README
    write_file(
        os.path.join(base, "README.md"),
        f"""
        # {project_name.replace('_', ' ')}

        ## 📖 Overview
        AI-driven Healthcare Analytics Dashboard for early disease prediction, visual insights, and data analysis.

        ## 🧩 Project Structure
        ```
        data/              # Raw and processed datasets
        notebooks/         # Jupyter notebooks for EDA and modeling
        src/               # Source code (modules for ML & dashboard)
        tests/             # Unit tests
        reports/           # Results, visualizations, reports
        ```

        ## 🚀 Setup
        ```bash
        pip install -r requirements.txt
        python src/main.py
        ```

        ## ⚙️ Features
        - Automated data preprocessing
        - Model training and evaluation
        - Interactive dashboard
        - Modular and production-ready structure

        ## 📄 License
        MIT License
        """,
    )

    # .gitignore
    write_file(
        os.path.join(base, ".gitignore"),
        """
        __pycache__/
        .ipynb_checkpoints/
        .env
        venv/
        *.pyc
        *.pyo
        .DS_Store
        data/raw/
        data/processed/
        reports/results/
        """,
    )

    # setup.py
    write_file(
        os.path.join(base, "setup.py"),
        f"""
        from setuptools import setup, find_packages

        setup(
            name="{project_name.lower()}",
            version="0.1.0",
            author="Parth Chavan",
            author_email="parth@example.com",
            description="AI-driven Healthcare Analytics Dashboard with ML & Visualization",
            packages=find_packages(where="src"),
            package_dir={{"": "src"}},
            install_requires=[],
            python_requires=">=3.8",
        )
        """,
    )

    # requirements.txt
    write_file(
        os.path.join(base, "requirements.txt"),
        """
        pandas
        numpy
        scikit-learn
        matplotlib
        seaborn
        plotly
        streamlit
        jupyter
        joblib
        flask
        """,
    )


def create_code_templates(base):
    src_path = os.path.join(base, "src")

    # main.py
    write_file(
        os.path.join(src_path, "main.py"),
        """
        from data_processing.clean_data import preprocess_data
        from model_training.train import train_model
        from dashboard.app import run_dashboard

        if __name__ == "__main__":
            print("🚀 Starting AI Healthcare Analytics System...")
            preprocess_data()
            model = train_model()
            run_dashboard(model)
        """,
    )

    # data_processing/clean_data.py
    write_file(
        os.path.join(src_path, "data_processing", "clean_data.py"),
        """
        import pandas as pd

        def preprocess_data():
            print("🔄 Preprocessing data...")
            # Load dataset
            # Perform cleaning, encoding, normalization
            # Save processed data
            print("✅ Data preprocessing completed.")
            return pd.DataFrame()
        """,
    )

    # model_training/train.py
    write_file(
        os.path.join(src_path, "model_training", "train.py"),
        """
        from sklearn.model_selection import train_test_split
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import accuracy_score
        import joblib

        def train_model():
            print("🤖 Training model...")
            # Example dataset (placeholder)
            X = [[0,1],[1,0],[1,1],[0,0]]
            y = [1,1,0,0]

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)
            model = RandomForestClassifier()
            model.fit(X_train, y_train)
            preds = model.predict(X_test)
            acc = accuracy_score(y_test, preds)
            print(f"✅ Model trained with accuracy: {acc:.2f}")
            joblib.dump(model, "reports/results/model.pkl")
            return model
        """,
    )

    # dashboard/app.py
    write_file(
        os.path.join(src_path, "dashboard", "app.py"),
        """
        import streamlit as st
        import joblib

        def run_dashboard(model=None):
            st.title("🏥 AI-Driven Healthcare Analytics Dashboard")
            st.write("Visualize healthcare data and get AI-driven predictions.")

            uploaded = st.file_uploader("Upload CSV for prediction", type=["csv"])
            if uploaded:
                st.success("File uploaded successfully.")
                st.dataframe(uploaded)

            st.sidebar.header("Model Info")
            st.sidebar.write("RandomForestClassifier (Demo)")
        """,
    )

    # sample notebook
    notebook_path = os.path.join(base, "notebooks", "EDA", "01_data_exploration.ipynb")
    write_file(
        notebook_path,
        """
        {
         "cells": [
          {
           "cell_type": "markdown",
           "metadata": {},
           "source": ["# 🧠 Data Exploration Notebook"]
          },
          {
           "cell_type": "code",
           "metadata": {},
           "source": ["import pandas as pd\\nimport matplotlib.pyplot as plt\\nprint('Notebook ready!')"]
          }
         ],
         "metadata": {},
         "nbformat": 4,
         "nbformat_minor": 5
        }
        """,
    )


def init_git_repo(base):
    try:
        subprocess.run(["git", "init"], cwd=base, check=True)
        subprocess.run(["git", "add", "."], cwd=base, check=True)
        subprocess.run(["git", "commit", "-m", "Initial commit: project structure setup"], cwd=base, check=True)
        print("✅ Git repository initialized and first commit created.")
    except Exception as e:
        print("⚠️ Git not initialized:", e)


# ====================================
# MAIN
# ====================================
def main():
    print(f"🏗️ Setting up project: {project_name}")
    create_structure(project_name, structure)
    create_base_files(project_name)
    create_code_templates(project_name)
    init_git_repo(project_name)
    print(f"✅ Project '{project_name}' setup complete!")


if __name__ == "__main__":
    main()

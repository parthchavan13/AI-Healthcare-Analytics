from setuptools import setup, find_packages

setup(
    name="ai_healthcare_analytics",
    version="0.1.0",
    author="Parth Chavan",
    author_email="chavanparth1311@gmail.com",
    description="AI-driven Healthcare Analytics Dashboard with ML & Visualization",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[],
    python_requires=">=3.8",
)

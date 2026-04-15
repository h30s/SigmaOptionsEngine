from setuptools import find_namespace_packages, setup


setup(
    name="optiquant-toolkit",
    version="1.0",
    packages=find_namespace_packages(),
    include_package_data=True,
    url="",
    description="European call and put option pricing using multiple numerical and statistical models.",
    python_requires=">=3.8",
    install_requires=[
        "numpy==2.1.1",
        "yfinance==0.2.43",
        "scipy==1.14.1",
        "matplotlib==3.9.2",
        "streamlit==1.38.0",
        "seaborn==0.13.2",
        "plotly==5.24.1",
        "scikit-learn==1.5.2",
    ],
)

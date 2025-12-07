from setuptools import setup, find_packages

setup(
    name="embedding",
    version="0.1.0",
    description="Add your description here",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    # packages=find_packages(), # Not using find_packages due to flat layout
    py_modules=["agent", "main", "retrive", "utils"],
    python_requires=">=3.13",
    install_requires=[
        "openai-agents",
        "cohere>=5.20.0",
        "qdrant-client>=1.16.1",
        "requests>=2.32.5",
        "trafilatura>=2.0.0",
        "python-dotenv",
    ],
)
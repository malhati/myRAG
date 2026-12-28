# Retrieval-Augmented Generation (RAG) Project

## Overview

This project implements a **Retrieval-Augmented Generation (RAG)** pipeline in Python. By combining document retrieval with a Large Language Model (LLM), this application grounds AI-generated responses in your custom data sources—reducing hallucinations and improving accuracy for domain-specific queries.

### Key Features

* **Document Ingestion:** Load and process custom text, PDFs, or Markdown files.

* **Vector Embeddings:** Convert document chunks into semantic vectors for fast similarity search.

* **Contextual Generation:** Retrieve the most relevant context and pass it to the LLM for accurate, source-backed answers.

## Prerequisites & Installation

Before running the project, you need to set up your Python environment. Using **Conda** is recommended to keep your project dependencies isolated.

### 1. Install Python & Conda

Installing **Miniconda** (a lightweight version of Anaconda) installs both Conda and Python at the same time.

1. Download the Miniconda installer for your operating system (Windows, macOS, or Linux) from the [official Conda website](https://docs.conda.io/en/latest/miniconda.html).

2. Run the installer and follow the on-screen prompts.

   * *Windows tip:* You can use the "Anaconda Prompt" installed with Miniconda to run commands.

3. Verify the installation by opening your terminal (or Anaconda Prompt) and running:

   ```
   conda --version
   python --version
   
   ```

### 2. Clone the Repository

If you haven't already, clone the project and navigate into the project directory:

```
git clone https://github.com/malhati/myRAG
cd myRAG

```

### 3. Create & Activate a Conda Environment

Create a dedicated virtual environment for this project (Python 3.10 or 3.11 is recommended for most RAG libraries):

```
conda create -n rag-env python=3.11 -y

```

Activate the newly created environment:

```
conda activate rag-env

```

## Installing Packages (`requirements.txt`)

Once your Conda environment is active, install all required Python packages using the `requirements.txt` file:

```
pip install -r requirements.txt

```

> **Note:** Always ensure `(rag-env)` is visible at the beginning of your terminal prompt before installing packages or running the project.


## Usage : 
```
uvicorn main:app --host 0.0.0.0 --port 5000
```

> **Note:** Can change a host value and port value as you want 
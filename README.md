# Automated Feature Extraction from Version Control Artifacts in GitHub Repositories

## Project Overview

This repository implements the methodology presented in the research paper [_"Automated Feature Extraction from Control Artifacts in GitHub Repositories"_ published in the Journal of Electrical Systems.](https://journal.esrgroups.org/jes/article/view/7091)

The project focuses on parsing and semantically embedding control artifacts from GitHub repositories. Control artifacts — such as description with GitHub issues, commit messages, pull requests — often contain critical information about the operational behavior of software projects. However, they are typically ignored or underutilized in repository mining efforts.

## Motivation

Large Language Models (LLMs) in Software Engineering

By automating the extraction of features from artifacts, we aim to make it easier to conduct large-scale studies on automated documentation, detect anti-patterns, or even generate intelligent suggestions for workflow design.

## Components

The pipeline implemented in this repository follows these main phases:

### Artifact Detection

Selenium scraping of:

- issue descriptions
- commit messages
- pull requests

### Preprocessing

- Cleaning
- Removal of comments and environment-specific tokens
- Token normalization (e.g., replacing hardcoded variables with placeholders)
- Chunking via LangChain CharacterTextSplitter

### Feature Extraction

- BART Abstractive Summarization: _facebook/bart-large-cnn_
- BERT Extractive Summarization: _bert-extractive-summarizer_
- Synopsis Generation: _GPT_

![System Design](images/system_design.png)

## Outcomes

We compare generated README against ground-truth release notes for 22 GitHub repositories studied:

- BERTScore over 0.88
- F1-scores consistently above 0.85

![Results](images/sample_output.png)

## Citation

```bibtex
@article{vaghulade2024automated,
  title        = {Automated Feature Extraction from Version Control Artifacts in GitHub Repositories},
  author       = {Vaghulade, Maitreya and Dalal, Urav and Fargose, Sean and Shah, Devang and Maniar, Kush and Bhowmick, Kiran and Narvekar, Meera},
  journal      = {Journal of Electrical Systems},
  volume       = {20},
  number       = {10s},
  pages        = {8246--8252},
  year         = {2024},
  month        = jul,
  doi          = {10.52783/jes.7091},
  url          = {https://doi.org/10.52783/jes.7091}
}
```

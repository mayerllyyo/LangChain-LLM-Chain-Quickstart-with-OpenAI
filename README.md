# LangChain-LLM-Chain-Quickstart-with-OpenAI

This repository contains a basic implementation of LangChain using OpenAI as the language model. It's an introductory project designed to understand the fundamental concepts of LangChain and how to build simple chains to interact with LLMs.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### What is LangChain?

LangChain is a framework that facilitates the development of applications powered by large language models (LLMs). It allows you to:
- Create reusable prompt chains
- Manage conversation memory
- Integrate multiple data sources
- Build intelligent agents

### Architecture

```
┌─────────────────┐
│   User          │
│   (Input)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LangChain      │
│  Prompt         │
│  Template       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  OpenAI API     │
│  (GPT-4/3.5)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Response      │
│   (Output)      │
└─────────────────┘
```

### Prerequisites

Before you begin, you need:

1. Python 3.8 or higher installed
2. An OpenAI account with API access
3. OpenAI API Key (obtain at https://platform.openai.com/api-keys)

```bash
python --version  # Should be 3.8 or higher
```

### Installing

A step by step series of examples that tell you how to get a development environment running

Step 1: Clone the repository

```bash
git clone https://github.com/mayerllyyo/LangChain-LLM-Chain-Quickstart-with-OpenAI
cd LangChain-LLM-Chain-Quickstart-with-OpenAI
```

Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

Step 3: Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

Open the `.env` file and add your API key:

```
OPENAI_API_KEY=your-api-key-here
```

Step 4: Run the application

```bash
python app.py
```

## Example output

![output](assets/Output.png)

## Built With

* [LangChain](https://python.langchain.com/) - Framework for LLM applications
* [OpenAI API](https://platform.openai.com/) - Large Language Model provider
* [Python-dotenv](https://pypi.org/project/python-dotenv/) - Environment variable management

## Author

- **Mayerlly Suárez Correa** [mayerllyyo](https://github.com/mayerllyyo)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

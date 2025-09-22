# User Story Generator with INVEST Principles

A tool that generates and refines user stories based on product descriptions using LangChain and Groq LLM.

## Features

1. User Inputs Product Description/Backlogs
2. Generates perfect User stories based on INVEST Principles
3. Creates a feedback loop for story refinement
4. Includes visualization of the processing flow

## Architecture

- **State Management**: Handles description, generated stories, and feedback
- **Nodes**: 
  - Generator: Creates initial user stories
  - Reflector: Evaluates and provides feedback on stories
- **Visualization**: Generates a Mermaid diagram showing the process flow

## Requirements

- Python 3.10 or higher
- Groq API key (set in .env file)
- Node.js (for Mermaid CLI)

## Installation

1. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Mermaid CLI (optional, for graph visualization):
```bash
npm install -g @mermaid-js/mermaid-cli
```

4. Create a .env file with your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

## Usage

1. Run the main script:
```bash
python graph.py
```

2. The script will:
   - Generate user stories based on the input description
   - Evaluate stories using INVEST principles
   - Provide feedback and refinements
   - Create a visual representation of the process (graph.png)

## Components

- `graph.py`: Main script that orchestrates the process
- `generate_node.py`: Handles user story generation
- `reflection_node.py`: Evaluates stories using INVEST principles
- `state.py`: Defines the state management structure
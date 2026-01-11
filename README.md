# Database Matchmaker 🏆

An AI-powered database referee that helps you choose between PostgreSQL, MongoDB, and Pinecone based on your specific requirements.

## Features

- **Interactive Questionnaire**: Answer questions about data structure, ACID needs, scale, AI integration, and query complexity
- **Smart Scoring System**: Calculates compatibility scores for each database type
- **Detailed Recommendations**: Get explanations of strengths, weaknesses, and best use cases
- **Trade-off Analysis**: Understand the pros and cons of each database option

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

3. Open your browser to `http://localhost:8501`

## How It Works

The Database Matchmaker evaluates your needs across five key dimensions:

1. **Data Structure**: From highly structured to vector embeddings
2. **ACID Requirements**: Critical for financial apps to low for analytics
3. **Scale**: From small single-server to massive distributed systems
4. **AI Integration**: From no AI to advanced vector operations
5. **Query Complexity**: From simple CRUD to complex similarity search

Based on your answers, it scores each database and provides a recommendation with detailed explanations.

## Database Options

- **PostgreSQL**: Best for structured data, complex queries, and ACID compliance
- **MongoDB**: Ideal for flexible schemas, horizontal scaling, and rapid development
- **Pinecone**: Perfect for vector search, AI/ML applications, and semantic similarity

## Example Use Cases

- **E-commerce Platform**: Likely recommends PostgreSQL for transaction integrity
- **Content Management**: Often suggests MongoDB for schema flexibility
- **AI Recommendation System**: Typically points to Pinecone for vector operations
import streamlit as st
import pandas as pd
from dataclasses import dataclass
from typing import Dict, List, Tuple

@dataclass
class DatabaseScore:
    postgresql: float = 0.0
    mongodb: float = 0.0
    pinecone: float = 0.0

class DatabaseMatchmaker:
    def __init__(self):
        self.scores = DatabaseScore()
        
    def calculate_scores(self, answers: Dict) -> DatabaseScore:
        """Calculate compatibility scores based on user answers"""
        scores = DatabaseScore()
        
        # Data structure scoring
        if answers['data_structure'] == 'Highly structured with fixed schema':
            scores.postgresql += 3
            scores.mongodb += 1
            scores.pinecone += 1
        elif answers['data_structure'] == 'Semi-structured with some flexibility':
            scores.postgresql += 2
            scores.mongodb += 3
            scores.pinecone += 2
        elif answers['data_structure'] == 'Unstructured or highly variable':
            scores.postgresql += 1
            scores.mongodb += 3
            scores.pinecone += 2
        elif answers['data_structure'] == 'Vector embeddings and similarity search':
            scores.postgresql += 1
            scores.mongodb += 1
            scores.pinecone += 3
            
        # ACID requirements scoring
        if answers['acid_needs'] == 'Critical - financial/banking operations':
            scores.postgresql += 3
            scores.mongodb += 1
            scores.pinecone += 0
        elif answers['acid_needs'] == 'Important - e-commerce/user data':
            scores.postgresql += 2
            scores.mongodb += 2
            scores.pinecone += 1
        elif answers['acid_needs'] == 'Moderate - content management':
            scores.postgresql += 1
            scores.mongodb += 2
            scores.pinecone += 1
        elif answers['acid_needs'] == 'Low - analytics/logging':
            scores.postgresql += 1
            scores.mongodb += 3
            scores.pinecone += 2
            
        # Scale requirements
        if answers['scale'] == 'Small (< 1GB, single server)':
            scores.postgresql += 3
            scores.mongodb += 2
            scores.pinecone += 2
        elif answers['scale'] == 'Medium (1-100GB, few servers)':
            scores.postgresql += 2
            scores.mongodb += 3
            scores.pinecone += 3
        elif answers['scale'] == 'Large (100GB+, distributed)':
            scores.postgresql += 1
            scores.mongodb += 3
            scores.pinecone += 3
        elif answers['scale'] == 'Massive (TB+, global distribution)':
            scores.postgresql += 1
            scores.mongodb += 3
            scores.pinecone += 2
            
        # AI integration scoring
        if answers['ai_integration'] == 'No AI features planned':
            scores.postgresql += 2
            scores.mongodb += 2
            scores.pinecone += 0
        elif answers['ai_integration'] == 'Basic ML analytics':
            scores.postgresql += 2
            scores.mongodb += 2
            scores.pinecone += 1
        elif answers['ai_integration'] == 'Semantic search and recommendations':
            scores.postgresql += 1
            scores.mongodb += 2
            scores.pinecone += 3
        elif answers['ai_integration'] == 'Advanced vector operations and RAG':
            scores.postgresql += 1
            scores.mongodb += 1
            scores.pinecone += 3
            
        # Query complexity
        if answers['query_complexity'] == 'Simple CRUD operations':
            scores.postgresql += 2
            scores.mongodb += 3
            scores.pinecone += 2
        elif answers['query_complexity'] == 'Complex joins and aggregations':
            scores.postgresql += 3
            scores.mongodb += 2
            scores.pinecone += 1
        elif answers['query_complexity'] == 'Full-text search':
            scores.postgresql += 2
            scores.mongodb += 3
            scores.pinecone += 2
        elif answers['query_complexity'] == 'Vector similarity search':
            scores.postgresql += 1
            scores.mongodb += 1
            scores.pinecone += 3
            
        return scores
    
    def get_recommendation(self, scores: DatabaseScore) -> Tuple[str, str, Dict]:
        """Get the top recommendation with explanation"""
        score_dict = {
            'PostgreSQL': scores.postgresql,
            'MongoDB': scores.mongodb,
            'Pinecone': scores.pinecone
        }
        
        winner = max(score_dict, key=score_dict.get)
        
        explanations = {
            'PostgreSQL': {
                'strengths': ['ACID compliance', 'Complex queries & joins', 'Mature ecosystem', 'Strong consistency'],
                'weaknesses': ['Less flexible schema', 'Vertical scaling limits', 'Complex setup for sharding'],
                'best_for': 'Financial systems, e-commerce, applications requiring complex relationships'
            },
            'MongoDB': {
                'strengths': ['Flexible schema', 'Horizontal scaling', 'Rich query language', 'Fast development'],
                'weaknesses': ['Eventual consistency', 'Memory usage', 'Complex transactions'],
                'best_for': 'Content management, catalogs, real-time analytics, rapid prototyping'
            },
            'Pinecone': {
                'strengths': ['Vector similarity search', 'AI/ML optimized', 'Managed service', 'Fast retrieval'],
                'weaknesses': ['Limited query types', 'Vendor lock-in', 'Cost at scale', 'Specialized use case'],
                'best_for': 'Recommendation systems, semantic search, RAG applications, AI-powered features'
            }
        }
        
        return winner, f"Based on your requirements, {winner} is the best match!", explanations

def main():
    st.set_page_config(
        page_title="Database Matchmaker 🏆",
        page_icon="🏆",
        layout="wide"
    )
    
    st.title("🏆 Database Matchmaker")
    st.subheader("Your AI-Powered Database Referee")
    st.write("Answer a few questions and I'll help you choose between PostgreSQL, MongoDB, and Pinecone!")
    
    # Initialize session state
    if 'answers' not in st.session_state:
        st.session_state.answers = {}
    
    # Create the questionnaire
    with st.form("database_questionnaire"):
        st.header("📋 Tell me about your project:")
        
        # Data structure question
        data_structure = st.selectbox(
            "What type of data will you primarily store?",
            [
                "Highly structured with fixed schema",
                "Semi-structured with some flexibility", 
                "Unstructured or highly variable",
                "Vector embeddings and similarity search"
            ],
            help="This affects schema flexibility and query capabilities"
        )
        
        # ACID requirements
        acid_needs = st.selectbox(
            "How critical are ACID transactions for your use case?",
            [
                "Critical - financial/banking operations",
                "Important - e-commerce/user data",
                "Moderate - content management", 
                "Low - analytics/logging"
            ],
            help="ACID ensures data consistency and reliability"
        )
        
        # Scale requirements
        scale = st.selectbox(
            "What scale do you expect?",
            [
                "Small (< 1GB, single server)",
                "Medium (1-100GB, few servers)",
                "Large (100GB+, distributed)",
                "Massive (TB+, global distribution)"
            ],
            help="This affects architecture and scaling strategy"
        )
        
        # AI integration
        ai_integration = st.selectbox(
            "What AI/ML features do you need?",
            [
                "No AI features planned",
                "Basic ML analytics",
                "Semantic search and recommendations",
                "Advanced vector operations and RAG"
            ],
            help="Vector databases excel at AI/ML workloads"
        )
        
        # Query complexity
        query_complexity = st.selectbox(
            "What types of queries will you run?",
            [
                "Simple CRUD operations",
                "Complex joins and aggregations",
                "Full-text search",
                "Vector similarity search"
            ],
            help="Different databases excel at different query types"
        )
        
        submitted = st.form_submit_button("🎯 Get My Database Recommendation!")
        
        if submitted:
            st.session_state.answers = {
                'data_structure': data_structure,
                'acid_needs': acid_needs,
                'scale': scale,
                'ai_integration': ai_integration,
                'query_complexity': query_complexity
            }
    
    # Show results if form is submitted
    if st.session_state.answers:
        matchmaker = DatabaseMatchmaker()
        scores = matchmaker.calculate_scores(st.session_state.answers)
        winner, message, explanations = matchmaker.get_recommendation(scores)
        
        st.success(message)
        
        # Display scores
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("PostgreSQL Score", f"{scores.postgresql:.1f}")
        with col2:
            st.metric("MongoDB Score", f"{scores.mongodb:.1f}")
        with col3:
            st.metric("Pinecone Score", f"{scores.pinecone:.1f}")
        
        # Detailed breakdown
        st.header(f"🏆 Winner: {winner}")
        
        winner_info = explanations[winner]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("✅ Strengths")
            for strength in winner_info['strengths']:
                st.write(f"• {strength}")
                
            st.subheader("🎯 Best For")
            st.write(winner_info['best_for'])
        
        with col2:
            st.subheader("⚠️ Considerations")
            for weakness in winner_info['weaknesses']:
                st.write(f"• {weakness}")
        
        # Show all database comparisons
        st.header("📊 Complete Database Breakdown")
        
        for db_name, db_info in explanations.items():
            with st.expander(f"{db_name} Details"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Strengths:**")
                    for strength in db_info['strengths']:
                        st.write(f"• {strength}")
                with col2:
                    st.write("**Considerations:**")
                    for weakness in db_info['weaknesses']:
                        st.write(f"• {weakness}")
                st.write(f"**Best for:** {db_info['best_for']}")

if __name__ == "__main__":
    main()
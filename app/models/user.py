from sqlalchemy import Column, String, DateTime, Text, Float, Integer, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    research_field = Column(String)
    institution = Column(String)
    education_level = Column(String)
    profile_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AgentSession(Base):
    __tablename__ = "agent_sessions"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, index=True)
    current_step = Column(String, default="motivation")
    session_data = Column(JSON)
    user_answers = Column(JSON)
    motivation_type = Column(JSON)
    knowledge_level = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TopicRecommendation(Base):
    __tablename__ = "topic_recommendations"
    
    id = Column(String, primary_key=True)
    session_id = Column(String, index=True)
    direction_name = Column(String)
    problem_definition = Column(Text)
    existing_theory = Column(Text)
    latest_progress = Column(Text)
    attempt_path = Column(Text)
    relevance_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

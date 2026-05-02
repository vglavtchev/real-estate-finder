from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class SavedSearch(Base):
    __tablename__ = "saved_searches"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    criteria = Column(JSON)  # {location, min_price, max_price, beds, baths, etc.}
    cadence = Column(String)  # daily, weekly, etc.
    last_run = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Property(Base):
    __tablename__ = "properties"
    
    id = Column(String, primary_key=True)  # Zillow/Redfin ID
    source = Column(String)  # zillow, redfin
    address = Column(String)
    price = Column(Float)
    beds = Column(Integer)
    baths = Column(Float)
    sqft = Column(Integer)
    description = Column(String)
    url = Column(String)
    images = Column(JSON)
    ai_insights = Column(JSON)  # Gemma analysis results
    last_seen = Column(DateTime, default=datetime.utcnow)
    first_seen = Column(DateTime, default=datetime.utcnow)

class PriceHistory(Base):
    __tablename__ = "price_history"
    
    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(String, ForeignKey("properties.id"))
    price = Column(Float)
    date = Column(DateTime, default=datetime.utcnow)

class MarketTrend(Base):
    __tablename__ = "market_trends"
    
    id = Column(Integer, primary_key=True, index=True)
    zip_code = Column(String)
    metric = Column(String)  # avg_price_sqft, inventory_count, etc.
    value = Column(Float)
    prediction = Column(Float, nullable=True)  # TimesFM prediction
    timestamp = Column(DateTime, default=datetime.utcnow)

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class SavedSearchBase(BaseModel):
    name: str
    criteria: Dict[str, Any]
    cadence: str
    is_active: bool = True

class SavedSearchCreate(SavedSearchBase):
    pass

class SavedSearch(SavedSearchBase):
    id: int
    last_run: Optional[datetime]
    created_at: datetime

    class Config:
        orm_mode = True

class PropertyBase(BaseModel):
    id: str
    source: str
    address: str
    price: float
    beds: int
    baths: float
    sqft: int
    description: Optional[str]
    url: str
    images: Optional[List[str]]
    ai_insights: Optional[Dict[str, Any]]

class Property(PropertyBase):
    last_seen: datetime
    first_seen: datetime

    class Config:
        orm_mode = True

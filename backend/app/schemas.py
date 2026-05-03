from pydantic import BaseModel, ConfigDict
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

    model_config = ConfigDict(from_attributes=True)

class PropertyBase(BaseModel):
    id: str
    source: str
    address: str
    price: float
    beds: Optional[int] = 0
    baths: Optional[float] = 0
    sqft: Optional[int] = 0
    description: Optional[str] = None
    url: str
    images: Optional[List[str]] = None
    ai_insights: Optional[Dict[str, Any]] = None

class Property(PropertyBase):
    last_seen: datetime
    first_seen: datetime

    model_config = ConfigDict(from_attributes=True)

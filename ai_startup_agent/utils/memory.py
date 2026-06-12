"""
utils/memory.py
Shared Context Memory using MongoDB.
All agents read/write here so downstream agents have full context.
"""

import os
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
MONGODB_DB  = os.getenv("MONGODB_DB", "startup_agent")


class SharedMemory:
    """
    MongoDB-backed shared context store for all agents in the pipeline.
    Each session gets a unique session_id so multiple runs don't collide.
    """

    def __init__(self, session_id: str):
        self.session_id = session_id
        client = MongoClient(MONGODB_URI)
        db = client[MONGODB_DB]
        self.collection = db["sessions"]

    def save(self, key: str, value):
        """Save or update a key for this session."""
        self.collection.update_one(
            {"session_id": self.session_id},
            {
                "$set": {
                    f"data.{key}": value,
                    "updated_at": datetime.utcnow(),
                }
            },
            upsert=True,
        )

    def get(self, key: str):
        """Get a value by key for this session."""
        doc = self.collection.find_one({"session_id": self.session_id})
        if doc:
            return doc.get("data", {}).get(key)
        return None

    def get_all(self) -> dict:
        """Get all context data for this session."""
        doc = self.collection.find_one({"session_id": self.session_id})
        if doc:
            return doc.get("data", {})
        return {}

    def clear(self):
        """Clear session data (for fresh runs)."""
        self.collection.delete_one({"session_id": self.session_id})

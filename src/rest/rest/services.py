"""
Service layer for MongoDB operations.
This module provides abstraction for database operations following the Single Responsibility Principle.
"""
import logging
from datetime import datetime
from pymongo import MongoClient
import os


class TodoService:
    """
    Service class for Todo operations.
    Encapsulates MongoDB operations and provides a clean interface for the views.
    """
    
    COLLECTION_NAME = 'todos'
    
    def __init__(self, db):
        """
        Initialize the service with a database instance.
        
        Args:
            db: MongoDB database instance
        """
        self.db = db
        self.collection = db[self.COLLECTION_NAME]
    
    def get_all_todos(self):
        """
        Retrieve all todos from the database.
        
        Returns:
            list: List of todo dictionaries with serialized ObjectIds
        """
        try:
            todos = list(self.collection.find({}))
            return self._serialize_todos(todos)
        except Exception as e:
            logging.error(f"Error fetching todos from database: {str(e)}")
            raise
    
    def create_todo(self, description):
        """
        Create a new todo in the database.
        
        Args:
            description (str): The todo description
            
        Returns:
            dict: The created todo with serialized ObjectId
        """
        try:
            todo_doc = {
                'description': description,
                'created_at': datetime.now().isoformat()
            }
            result = self.collection.insert_one(todo_doc)
            
            return {
                'id': str(result.inserted_id),
                'description': description,
                'created_at': todo_doc['created_at']
            }
        except Exception as e:
            logging.error(f"Error creating todo in database: {str(e)}")
            raise
    
    def _serialize_todos(self, todos):
        """
        Serialize MongoDB documents by converting ObjectIds to strings.
        
        Args:
            todos: List of MongoDB documents
            
        Returns:
            list: List of serialized todo dictionaries
        """
        serialized = []
        for todo in todos:
            serialized.append({
                'id': str(todo['_id']),
                'description': todo.get('description', ''),
                'created_at': todo.get('created_at', datetime.now().isoformat())
            })
        return serialized


def get_todo_service():
    """
    Factory function to create and return a TodoService instance.
    This provides a single point of database connection management.
    
    Returns:
        TodoService: Configured service instance
    """
    mongo_uri = f"mongodb://{os.environ['MONGO_HOST']}:{os.environ['MONGO_PORT']}"
    client = MongoClient(mongo_uri)
    db = client['test_db']
    return TodoService(db)


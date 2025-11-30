from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import logging

from .services import get_todo_service


class TodoListView(APIView):
    """
    API view for managing todos.
    Handles HTTP requests and delegates business logic to the service layer.
    """

    def get(self, request):
        """
        Retrieve all todo items from MongoDB.
        
        Returns:
            Response: JSON response containing list of todos
        """
        try:
            todo_service = get_todo_service()
            todos = todo_service.get_all_todos()
            return Response({'todos': todos}, status=status.HTTP_200_OK)
        except Exception as e:
            logging.error(f"Error in GET /todos/: {str(e)}")
            return Response(
                {'error': 'Failed to fetch todos'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
    def post(self, request):
        """
        Create a new todo item in MongoDB.
        
        Expected request body:
            {
                "description": "string"
            }
        
        Returns:
            Response: JSON response containing the created todo
        """
        try:
            # Validate request data
            description = request.data.get('description', '').strip()
            if not description:
                return Response(
                    {'error': 'Description is required'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Create todo using service layer
            todo_service = get_todo_service()
            created_todo = todo_service.create_todo(description)
            
            return Response(created_todo, status=status.HTTP_201_CREATED)
        except ValueError as e:
            logging.error(f"Validation error in POST /todos/: {str(e)}")
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            logging.error(f"Error in POST /todos/: {str(e)}")
            return Response(
                {'error': 'Failed to create todo'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


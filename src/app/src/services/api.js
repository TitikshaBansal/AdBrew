/**
 * API service module for Todo operations.
 * Provides abstraction for API calls and centralizes API configuration.
 */

const API_BASE_URL = 'http://localhost:8000';

/**
 * Fetches all todos from the backend API.
 * 
 * @returns {Promise<Array>} Array of todo objects
 * @throws {Error} If the API request fails
 */
export const fetchTodos = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/todos/`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data.todos || [];
  } catch (error) {
    console.error('Error fetching todos:', error);
    throw new Error(`Failed to fetch todos: ${error.message}`);
  }
};

/**
 * Creates a new todo via the backend API.
 * 
 * @param {string} description - The todo description
 * @returns {Promise<Object>} The created todo object
 * @throws {Error} If the API request fails
 */
export const createTodo = async (description) => {
  try {
    const response = await fetch(`${API_BASE_URL}/todos/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ description }),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Error creating todo:', error);
    throw new Error(`Failed to create todo: ${error.message}`);
  }
};


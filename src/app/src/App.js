import './App.css';
import { useState, useEffect } from 'react';
import { fetchTodos as apiFetchTodos, createTodo as apiCreateTodo } from './services/api';

export function App() {
  const [todos, setTodos] = useState([]);
  const [todoDescription, setTodoDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch todos from the API
  const loadTodos = async () => {
    try {
      setLoading(true);
      setError(null);
      const todosData = await apiFetchTodos();
      setTodos(todosData);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // Fetch todos on component mount
  useEffect(() => {
    loadTodos();
  }, []);

  // Handle form submission
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!todoDescription.trim()) {
      setError('Please enter a todo description');
      return;
    }

    try {
      setLoading(true);
      setError(null);
      
      await apiCreateTodo(todoDescription);

      // Clear the input field
      setTodoDescription('');
      
      // Refresh the todo list
      await loadTodos();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <div>
        <h1>List of TODOs</h1>
        {loading && todos.length === 0 && <p>Loading todos...</p>}
        {error && <p style={{ color: 'red' }}>{error}</p>}
        {todos.length === 0 && !loading ? (
          <p>No todos yet. Create one below!</p>
        ) : (
          <ul>
            {todos.map((todo) => (
              <li key={todo.id}>{todo.description}</li>
            ))}
          </ul>
        )}
      </div>
      <div>
        <h1>Create a ToDo</h1>
        <form onSubmit={handleSubmit}>
          <div>
            <label htmlFor="todo">ToDo: </label>
            <input
              type="text"
              id="todo"
              value={todoDescription}
              onChange={(e) => setTodoDescription(e.target.value)}
              disabled={loading}
            />
          </div>
          <div style={{ marginTop: "5px" }}>
            <button type="submit" disabled={loading}>
              {loading ? 'Adding...' : 'Add ToDo!'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default App;

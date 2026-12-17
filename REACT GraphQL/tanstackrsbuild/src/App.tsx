import './App.css';
import { useQuery } from "@tanstack/react-query";

const App = () => {
    // Первый запрос
    const { data: todos, isLoading: todosLoading } = useQuery({
        queryKey: ['todos'],
        queryFn: getTodos,
    });

    // Второй запрос
    const { data: users, isLoading: usersLoading, refetch: usersRefetch } = useQuery({
        queryKey: ['users'],
        queryFn: getUsers,
    });

    return (
        <div>
            <h2>Todos</h2>
            {todosLoading ? (
                <div>Loading todos...</div>
            ) : (
                <pre>{JSON.stringify(todos.slice(0, 5), null, 2)}</pre>
            )}

            <h2>Users</h2>
            {usersLoading ? (
                <div>Loading users...</div>
            ) : (
                <div>
                    <pre>{JSON.stringify(users.slice(0, 5), null, 2)}</pre>
                    <br/>
                    <br/>
                    <button onClick={() => usersRefetch()}>refetch</button>

                    <div>{todos[0].title}</div>
                </div>
            )}
        </div>
    );
};

// Функции запросов
const getTodos = async (): Promise<Todo[]> => {
    const response = await fetch("https://jsonplaceholder.typicode.com/todos");
    return response.json();
};

type Todo = {
    title: string;
}

const getUsers = async () => {
    const response = await fetch("https://jsonplaceholder.typicode.com/users");
    return response.json();
};

export default App;

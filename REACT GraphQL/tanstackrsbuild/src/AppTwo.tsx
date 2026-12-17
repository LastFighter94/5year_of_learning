import "./App.css";
import { useQuery } from "@tanstack/react-query";
import { useState } from "react";

// === Компонент с Todos ===
const TodosView = () => {
    const { data: todos, isLoading, isFetching } = useQuery({
        queryKey: ["todos"],
        queryFn: getTodos,
        staleTime: Infinity,   // считаем данные всегда свежими
        gcTime: 1000 * 60 * 5, // держим кэш 5 минут после того, как никому не нужен
    });

    if (isLoading) return <div>Loading todos...</div>;

    return (
        <div>
            <h2>Todos {isFetching && "(обновляется в фоне)"}</h2>
            {isLoading ? (
                <div>Загружаю в первый раз...</div>
            ) : (
                <pre>{JSON.stringify(todos?.slice(0, 5), null, 2)}</pre>
            )}
        </div>
    )
};

// === Компонент с Users ===
const UsersView = () => {
    const { data: users, isLoading, isFetching } = useQuery({
        queryKey: ["users"],
        queryFn: getUsers,
        staleTime: Infinity,   // считаем данные всегда свежими
        gcTime: 1000 * 60 * 5, // держим кэш 5 минут после того, как никому не нужен
    });

    return (
        <div>
            <h2>Todos {isFetching && "(обновляется в фоне)"}</h2>
            {isLoading ? (
                <div>Загружаю в первый раз...</div>
            ) : (
                <pre>{JSON.stringify(users?.slice(0, 5), null, 2)}</pre>
            )}
        </div>
    )
};

// === Основной App с toggle ===
const App = () => {
    const [activeView, setActiveView] = useState<"todos" | "users">("todos");

    return (
        <div>
            <div style={{ marginBottom: "1rem" }}>
                <button
                    onClick={() => setActiveView("todos")}
                    disabled={activeView === "todos"}
                >
                    Show Todos
                </button>
                <button
                    onClick={() => setActiveView("users")}
                    disabled={activeView === "users"}
                >
                    Show Users
                </button>
            </div>

            {activeView === "todos" ? <TodosView /> : <UsersView />}
        </div>
    );
};

// Функции запросов
const getTodos = async () => {
    const response = await fetch("https://jsonplaceholder.typicode.com/todos");
    return response.json();
};

const getUsers = async () => {
    const response = await fetch("https://jsonplaceholder.typicode.com/users");
    return response.json();
};

export default App;

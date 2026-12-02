import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { login } from "../services/auth";

function LoginPage() {
    const navigate = useNavigate();

    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (event) => {
        event.preventDefault();

        setError("");
        setLoading(true);

        try {
            await login(email, password);
            navigate("/");
        } catch (error) {
            const responseData = error.response?.data;

            if (responseData?.detail) {
                setError(responseData.detail);
            } else if (responseData) {
                setError("Неверная почта или пароль.");
            } else {
                setError("Не удалось связаться с сервером.");
            }
        } finally {
            setLoading(false);
        }
    };

    return (
        <main className="login-main">
            <section className="login-card">
                <div className="login-heading">
                    <span className="login-logo">◆ Staffly</span>
                    <h1>Вход в аккаунт</h1>
                    <p>Войдите, чтобы продолжить работу с платформой</p>
                </div>

                <form className="login-form" onSubmit={handleSubmit}>
                    <label>
                        Электронная почта
                        <input
                            type="email"
                            value={email}
                            onChange={(event) => setEmail(event.target.value)}
                            placeholder="example@mail.com"
                            required
                        />
                    </label>

                    <label>
                        Пароль
                        <input
                            type="password"
                            value={password}
                            onChange={(event) => setPassword(event.target.value)}
                            placeholder="Введите пароль"
                            required
                        />
                    </label>

                    {error && (
                        <p className="register-error">{error}</p>
                    )}

                    <button
                        type="submit"
                        className="login-submit"
                        disabled={loading}
                    >
                        {loading ? "Выполняется вход..." : "Войти"}
                    </button>
                </form>

                <div className="login-bottom">
                    <p>
                        Ещё нет аккаунта?{" "}
                        <Link to="/register">Зарегистрироваться</Link>
                    </p>
                </div>
            </section>
        </main>
    );
}

export default LoginPage;

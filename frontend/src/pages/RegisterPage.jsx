import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { registerApplicant, registerEmployer } from "../services/auth";

function RegisterPage() {
  const navigate = useNavigate();

  const [role, setRole] = useState("applicant");
  const [firstName, setFirstName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (password !== confirmPassword) {
      setError("Пароли не совпадают.");
      return;
    }

    if (password.length < 8) {
      setError("Пароль должен содержать не менее 8 символов.");
      return;
    }

    setLoading(true);

    try {
      const userData = {
        first_name: firstName.trim(),
        email: email.trim(),
        password,
      };

      if (role === "applicant") {
        await registerApplicant(userData);
      } else {
        await registerEmployer(userData);
      }

      navigate("/");
    } catch (err) {
      const data = err.response?.data;

      if (data && typeof data === "object") {
        const messages = Object.entries(data)
          .map(([field, value]) => {
            const message = Array.isArray(value)
              ? value.join(" ")
              : String(value);

            return `${field}: ${message}`;
          });

        setError(messages.join(" "));
      } else {
        setError("Не удалось зарегистрироваться. Попробуйте ещё раз.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="auth-page">
      <div className="auth-card">
        <h1>Создать аккаунт</h1>
        <p>Присоединяйтесь к Staffly</p>

        <div className="register-role">
          <button
            type="button"
            className={role === "applicant" ? "active" : ""}
            onClick={() => setRole("applicant")}
          >
            Соискатель
          </button>

          <button
            type="button"
            className={role === "employer" ? "active" : ""}
            onClick={() => setRole("employer")}
          >
            Работодатель
          </button>
        </div>

        <form onSubmit={handleSubmit}>
          <label>Имя</label>
          <input
            type="text"
            placeholder="Введите ваше имя"
            value={firstName}
            onChange={(e) => setFirstName(e.target.value)}
            required
          />

          <label>Электронная почта</label>
          <input
            type="email"
            placeholder="example@mail.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />

          <label>Пароль</label>
          <input
            type="password"
            placeholder="Минимум 8 символов"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            minLength={8}
            required
          />

          <label>Повторите пароль</label>
          <input
            type="password"
            placeholder="Повторите пароль"
            value={confirmPassword}
            onChange={(e) => setConfirmPassword(e.target.value)}
            required
          />

          {error && <div className="auth-error">{error}</div>}

          <button type="submit" disabled={loading}>
            {loading ? "Регистрация..." : "Зарегистрироваться"}
          </button>
        </form>

        <div className="auth-bottom">
          Уже есть аккаунт? <Link to="/login">Войти</Link>
        </div>
      </div>
    </main>
  );
}

export default RegisterPage;

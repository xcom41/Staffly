import React from "react";
import { Link } from "react-router-dom";

function Header() {
    return (
        <header className="header">
            <Link to="/" className="logo">
                <span className="logo-symbol">◆</span>
                Staffly
            </Link>

            <nav className="navigation">
                <Link to="/vacancies">Вакансии</Link>
                <Link to="/resumes">Резюме</Link>
                <Link to="/about">О нас</Link>
                <Link to="/contacts">Контакты</Link>
            </nav>

            <Link to="/login" className="login-button">
                Войти
            </Link>
        </header>
    );
}

export default Header;

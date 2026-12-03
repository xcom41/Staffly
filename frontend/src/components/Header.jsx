import React, { useEffect, useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { getCurrentUser, logout } from "../services/auth";

function Header() {
    const [user, setUser] = useState(null);
    const location = useLocation();
    const navigate = useNavigate();

    useEffect(() => {
        let active = true;

        const loadUser = async () => {
            const token = localStorage.getItem("access_token");

            if (!token) {
                setUser(null);
                return;
            }

            try {
                const data = await getCurrentUser();

                if (active) {
                    setUser(data);
                }
            } catch (error) {
                if (active) {
                    logout();
                    setUser(null);
                }
            }
        };

        loadUser();

        return () => {
            active = false;
        };
    }, [location.pathname]);

    const handleLogout = () => {
        logout();
        setUser(null);
        navigate("/");
    };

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

            <div className="header-actions">
                {user ? (
                    <>
                        <Link to="/account" className="header-user">
                            {user.first_name || user.email}
                        </Link>

                        <button
                            type="button"
                            className="header-logout"
                            onClick={handleLogout}
                        >
                            Выйти
                        </button>
                    </>
                ) : (
                    <Link to="/login" className="login-button">
                        Войти
                    </Link>
                )}
            </div>
        </header>
    );
}

export default Header;

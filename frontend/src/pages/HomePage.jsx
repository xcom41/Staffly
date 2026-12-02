import React from "react";
import { Link } from "react-router-dom";

function HomePage() {
    return (
        <div className="page-container">
            <main className="home-main">
                <h1 className="page-title">Главная</h1>

                <section className="welcome-card">
                    <h2>Поиск работодателей и соискателей</h2>

                    <p className="welcome-description">
                        Staffly — веб-платформа кадрового агентства,
                        которая помогает соискателям находить работу,
                        а работодателям — подходящих сотрудников.
                    </p>

                    <p className="welcome-details">
                        Создайте профиль, разместите резюме или вакансию
                        и начните поиск возможностей для сотрудничества.
                    </p>
                </section>

                <section className="home-cards">
                    <article className="home-card lavender-card">
                        <h2>Поиск вакансий</h2>
                        <Link to="/vacancies" className="card-button">
                            Перейти
                        </Link>
                    </article>

                    <article className="home-card white-card">
                        <h2>Поиск резюме</h2>
                        <Link to="/resumes" className="card-button">
                            Перейти
                        </Link>
                    </article>

                    <article className="home-card lavender-card">
                        <h2>Помощь</h2>
                        <Link to="/help" className="card-button">
                            Перейти
                        </Link>
                    </article>
                </section>
            </main>
        </div>
    );
}

export default HomePage;
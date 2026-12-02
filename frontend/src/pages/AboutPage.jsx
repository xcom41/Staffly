import React from "react";

function AboutPage() {
    return (
        <main className="about-main">
            <h1 className="page-title">О нас</h1>

            <section className="welcome-card about-intro">
                <h2>Кадровое агентство Staffly</h2>

                <p className="welcome-description">
                    Staffly — платформа для взаимодействия соискателей,
                    работодателей и специалистов по подбору персонала.
                </p>

                <p className="welcome-details">
                    Мы помогаем находить подходящие вакансии, подбирать
                    квалифицированных сотрудников и организовывать процесс
                    трудоустройства в одном удобном пространстве.
                </p>
            </section>

            <section className="about-cards">
                <article className="home-card lavender-card">
                    <h2>Для соискателей</h2>
                    <p>
                        Создавайте резюме, находите подходящие вакансии
                        и отслеживайте свои отклики.
                    </p>
                </article>

                <article className="home-card white-card">
                    <h2>Для работодателей</h2>
                    <p>
                        Размещайте вакансии, просматривайте резюме
                        и находите новых сотрудников.
                    </p>
                </article>

                <article className="home-card lavender-card">
                    <h2>Для кадровых специалистов</h2>
                    <p>
                        Управляйте подбором персонала, собеседованиями
                        и этапами найма.
                    </p>
                </article>
            </section>
        </main>
    );
}

export default AboutPage;

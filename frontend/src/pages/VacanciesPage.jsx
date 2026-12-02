import React, { useState } from "react";

const vacancies = [
    {
        id: 1,
        title: "Frontend-разработчик",
        description: "Разработка пользовательских интерфейсов на React.",
        city: "Киров",
        salary: "от 70 000 ₽",
        experience: "От 1 года",
        format: "Удалённо",
    },
    {
        id: 2,
        title: "Python-разработчик",
        description: "Разработка серверной части веб-приложений на Python.",
        city: "Москва",
        salary: "от 100 000 ₽",
        experience: "От 2 лет",
        format: "Гибрид",
    },
    {
        id: 3,
        title: "Менеджер по персоналу",
        description: "Подбор сотрудников и проведение собеседований.",
        city: "Киров",
        salary: "от 50 000 ₽",
        experience: "Без опыта",
        format: "В офисе",
    },
];

function VacanciesPage() {
    const [search, setSearch] = useState("");
    const [city, setCity] = useState("");
    const [format, setFormat] = useState("");
    const [experience, setExperience] = useState("");

    const filteredVacancies = vacancies.filter((vacancy) => {
        const matchesSearch =
            vacancy.title.toLowerCase().includes(search.toLowerCase()) ||
            vacancy.description.toLowerCase().includes(search.toLowerCase());

        const matchesCity = !city || vacancy.city === city;
        const matchesFormat = !format || vacancy.format === format;
        const matchesExperience =
            !experience || vacancy.experience === experience;

        return (
            matchesSearch &&
            matchesCity &&
            matchesFormat &&
            matchesExperience
        );
    });

    return (
        <main className="vacancies-main">
            <h1 className="page-title">Вакансии</h1>

            <form
                className="vacancy-search"
                onSubmit={(event) => event.preventDefault()}
            >
                <input
                    type="text"
                    placeholder="Поиск вакансий"
                    value={search}
                    onChange={(event) => setSearch(event.target.value)}
                />

                <button type="submit">Найти</button>
            </form>

            <div className="vacancies-layout">
                <aside className="vacancy-filters">
                    <h2>Фильтры</h2>

                    <label>
                        Город
                        <select
                            value={city}
                            onChange={(event) => setCity(event.target.value)}
                        >
                            <option value="">Любой город</option>
                            <option value="Киров">Киров</option>
                            <option value="Москва">Москва</option>
                        </select>
                    </label>

                    <label>
                        Формат работы
                        <select
                            value={format}
                            onChange={(event) => setFormat(event.target.value)}
                        >
                            <option value="">Любой формат</option>
                            <option value="Удалённо">Удалённо</option>
                            <option value="Гибрид">Гибрид</option>
                            <option value="В офисе">В офисе</option>
                        </select>
                    </label>

                    <label>
                        Опыт работы
                        <select
                            value={experience}
                            onChange={(event) =>
                                setExperience(event.target.value)
                            }
                        >
                            <option value="">Любой опыт</option>
                            <option value="Без опыта">Без опыта</option>
                            <option value="От 1 года">От 1 года</option>
                            <option value="От 2 лет">От 2 лет</option>
                        </select>
                    </label>

                    <button
                        className="reset-filters"
                        type="button"
                        onClick={() => {
                            setCity("");
                            setFormat("");
                            setExperience("");
                            setSearch("");
                        }}
                    >
                        Сбросить фильтры
                    </button>
                </aside>

                <section className="vacancy-list">
                    {filteredVacancies.length > 0 ? (
                        filteredVacancies.map((vacancy) => (
                            <article
                                className="vacancy-card"
                                key={vacancy.id}
                            >
                                <h2>{vacancy.title}</h2>

                                <p className="vacancy-description">
                                    {vacancy.description}
                                </p>

                                <div className="vacancy-info">
                                    <span>{vacancy.city}</span>
                                    <span>{vacancy.salary}</span>
                                    <span>{vacancy.experience}</span>
                                    <span>{vacancy.format}</span>
                                </div>
                            </article>
                        ))
                    ) : (
                        <div className="vacancy-empty">
                            Вакансии не найдены
                        </div>
                    )}
                </section>
            </div>
        </main>
    );
}

export default VacanciesPage;
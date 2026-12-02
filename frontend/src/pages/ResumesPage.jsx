import React, { useState } from "react";

const resumes = [
    {
        id: 1,
        name: "Александр Иванов",
        profession: "Frontend-разработчик",
        city: "Киров",
        experience: "От 2 лет",
        salary: "от 80 000 ₽",
        skills: "React, JavaScript, HTML, CSS"
    },
    {
        id: 2,
        name: "Мария Смирнова",
        profession: "Python-разработчик",
        city: "Москва",
        experience: "От 3 лет",
        salary: "от 100 000 ₽",
        skills: "Python, Django, PostgreSQL"
    },
    {
        id: 3,
        name: "Дмитрий Петров",
        profession: "Менеджер по персоналу",
        city: "Киров",
        experience: "Без опыта",
        salary: "от 45 000 ₽",
        skills: "Коммуникация, подбор персонала"
    }
];

function ResumesPage() {
    const [search, setSearch] = useState("");
    const [city, setCity] = useState("");
    const [experience, setExperience] = useState("");

    const filteredResumes = resumes.filter((resume) => {
        const searchText = search.toLowerCase();

        const matchesSearch =
            resume.name.toLowerCase().includes(searchText) ||
            resume.profession.toLowerCase().includes(searchText) ||
            resume.skills.toLowerCase().includes(searchText);

        const matchesCity = !city || resume.city === city;
        const matchesExperience =
            !experience || resume.experience === experience;

        return matchesSearch && matchesCity && matchesExperience;
    });

    const resetFilters = () => {
        setSearch("");
        setCity("");
        setExperience("");
    };

    return (
        <main className="resumes-main">
            <h1 className="page-title">Резюме</h1>

            <form
                className="vacancy-search"
                onSubmit={(event) => event.preventDefault()}
            >
                <input
                    type="text"
                    placeholder="Поиск резюме"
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
                            <option value="">Все города</option>
                            <option value="Киров">Киров</option>
                            <option value="Москва">Москва</option>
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
                            <option value="От 2 лет">От 2 лет</option>
                            <option value="От 3 лет">От 3 лет</option>
                        </select>
                    </label>

                    <button
                        type="button"
                        className="reset-filters"
                        onClick={resetFilters}
                    >
                        Сбросить фильтры
                    </button>
                </aside>

                <section className="vacancy-list">
                    <h2>Найденные резюме</h2>

                    {filteredResumes.length > 0 ? (
                        filteredResumes.map((resume) => (
                            <article className="vacancy-card" key={resume.id}>
                                <h3>{resume.profession}</h3>
                                <p className="resume-name">{resume.name}</p>
                                <p>{resume.skills}</p>

                                <div className="vacancy-info">
                                    <span>{resume.city}</span>
                                    <span>{resume.experience}</span>
                                    <span>{resume.salary}</span>
                                </div>
                            </article>
                        ))
                    ) : (
                        <div className="vacancy-empty">
                            По вашему запросу резюме не найдены.
                        </div>
                    )}
                </section>
            </div>
        </main>
    );
}

export default ResumesPage;

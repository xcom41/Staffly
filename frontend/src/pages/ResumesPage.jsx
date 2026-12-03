import React, { useEffect, useState } from "react";
import api from "../services/api";
import { getCities } from "../services/auth";
import { useNavigate } from "react-router-dom";

function ResumesPage() {
    const [resumes, setResumes] = useState([]);
    const [cities, setCities] = useState([]);
    const [search, setSearch] = useState("");
    const [city, setCity] = useState("");
    const [experience, setExperience] = useState("");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const navigate = useNavigate();

    useEffect(() => {
        const loadData = async () => {
            try {
                const [resumesResponse, citiesData] = await Promise.all([
                    api.get("resumes/"),
                    getCities(),
                ]);

                const resumesData = resumesResponse.data;
                setResumes(
                    Array.isArray(resumesData)
                        ? resumesData
                        : resumesData.results || []
                );

                setCities(citiesData);
            } catch (err) {
                setError("Не удалось загрузить резюме.");
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, []);

    const filteredResumes = resumes.filter((resume) => {
        const searchText = search.toLowerCase();

        const matchesSearch =
            resume.title?.toLowerCase().includes(searchText) ||
            resume.description?.toLowerCase().includes(searchText) ||
            resume.applicant_name?.toLowerCase().includes(searchText);

        const matchesCity =
            !city || String(resume.city) === city;

        const matchesExperience =
            !experience ||
            resume.experience_years >= Number(experience);

        return matchesSearch && matchesCity && matchesExperience;
    });

    const resetFilters = () => {
        setSearch("");
        setCity("");
        setExperience("");
    };

    if (loading) {
        return (
            <main className="resumes-main">
                <h1 className="page-title">Резюме</h1>
                <p>Загрузка резюме...</p>
            </main>
        );
    }

    return (
        <main className="resumes-main">
            <h1 className="page-title">Резюме</h1>

            {error && <div className="auth-error">{error}</div>}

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
                            {cities.map((item) => (
                                <option key={item.id} value={item.id}>
                                    {item.name}
                                </option>
                            ))}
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
                            <option value="0">Без опыта</option>
                            <option value="1">От 1 года</option>
                            <option value="2">От 2 лет</option>
                            <option value="3">От 3 лет</option>
                            <option value="5">От 5 лет</option>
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
                            <article className="vacancy-card resume-card" key={resume.id}>
                                <div className="resume-card-header">
                                    <div>
                                        <h3>{resume.title}</h3>
                                        <p className="resume-name">
                                            {resume.applicant_name || "Соискатель"}
                                        </p>
                                    </div>

                                    <span className="resume-status">
                                        Активное резюме
                                    </span>
                                </div>

                                <p className="resume-description">
                                    {resume.description}
                                </p>

                                <div className="resume-details">
                                    <div>
                                        <span>Город</span>
                                        <strong>{resume.city_name}</strong>
                                    </div>

                                    <div>
                                        <span>Специализация</span>
                                        <strong>{resume.specialization_name}</strong>
                                    </div>

                                    <div>
                                        <span>Формат работы</span>
                                        <strong>{resume.work_format_name}</strong>
                                    </div>

                                    <div>
                                        <span>Опыт работы</span>
                                        <strong>
                                            {resume.experience_years === 0
                                                ? "Без опыта"
                                                : `${resume.experience_years} лет`}
                                        </strong>
                                    </div>

                                    <div>
                                        <span>Зарплата</span>
                                        <strong>
                                            {resume.expected_salary
                                                ? `от ${Number(
                                                    resume.expected_salary
                                                ).toLocaleString("ru-RU")} ₽`
                                                : "Не указана"}
                                        </strong>
                                    </div>
                                </div>
                                <button
                                    type="button"
                                    className="resume-open-button"
                                    onClick={() => navigate(`/resumes/${resume.id}`)}
                                >
                                    Подробнее
                                </button>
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

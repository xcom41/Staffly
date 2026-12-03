import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import api from "../services/api";

function ResumeDetailPage() {
    const { id } = useParams();
    const navigate = useNavigate();

    const [resume, setResume] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        const loadResume = async () => {
            try {
                const response = await api.get(`resumes/${id}/`);
                setResume(response.data);
            } catch (err) {
                setError("Не удалось загрузить резюме.");
            } finally {
                setLoading(false);
            }
        };

        loadResume();
    }, [id]);

    if (loading) {
        return (
            <main className="resume-detail-page">
                <p>Загрузка резюме...</p>
            </main>
        );
    }

    if (error || !resume) {
        return (
            <main className="resume-detail-page">
                <div className="resume-detail-card">
                    <h2>{error || "Резюме не найдено"}</h2>
                    <button onClick={() => navigate("/resumes")}>
                        Вернуться к резюме
                    </button>
                </div>
            </main>
        );
    }

    return (
        <main className="resume-detail-page">
            <div className="resume-detail-card">
                <button
                    className="resume-back-button"
                    onClick={() => navigate("/resumes")}
                >
                    ← Все резюме
                </button>

                <div className="resume-detail-header">
                    <div>
                        <h1>{resume.title}</h1>
                        <p className="resume-detail-applicant">
                            {resume.applicant_name || "Соискатель"}
                        </p>
                    </div>

                    <span className="resume-status">
                        {resume.is_active ? "Активное резюме" : "Неактивное резюме"}
                    </span>
                </div>

                <section className="resume-detail-section">
                    <h2>О кандидате</h2>
                    <p>{resume.description}</p>
                </section>

                <section className="resume-detail-section">
                    <h2>Профессиональная информация</h2>

                    <div className="resume-detail-grid">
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
                            <span>Желаемая зарплата</span>
                            <strong>
                                {resume.expected_salary
                                    ? `${Number(
                                        resume.expected_salary
                                    ).toLocaleString("ru-RU")} ₽`
                                    : "Не указана"}
                            </strong>
                        </div>
                    </div>
                </section>

                <p className="resume-detail-date">
                    Резюме создано:{" "}
                    {new Date(resume.created_at).toLocaleDateString("ru-RU")}
                </p>
            </div>
        </main>
    );
}

export default ResumeDetailPage;

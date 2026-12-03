import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
    getCurrentUser,
    getMyResumes,
    getMyApplications,
    logout,
} from "../services/auth";
import api from "../services/api";

function AccountPage() {
    const navigate = useNavigate();

    const [user, setUser] = useState(null);
    const [resumes, setResumes] = useState([]);
    const [applications, setApplications] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        const loadAccount = async () => {
            const token = localStorage.getItem("access_token");

            if (!token) {
                navigate("/login", { replace: true });
                return;
            }

            try {
                const [userData, resumeData, applicationData] =
                    await Promise.all([
                        getCurrentUser(),
                        getMyResumes(),
                        getMyApplications(),
                    ]);

                setUser(userData);
                setResumes(resumeData);
                setApplications(applicationData);
            } catch (err) {
                if (err.response?.status === 401) {
                    logout();
                    navigate("/login", { replace: true });
                } else {
                    setError(
                        "Не удалось загрузить данные личного кабинета."
                    );
                }
            } finally {
                setLoading(false);
            }
        };

        loadAccount();
    }, [navigate]);

    const handleLogout = () => {
        logout();
        navigate("/login");
    };

    const handleDeleteResume = async (resumeId) => {
        const confirmed = window.confirm(
            "Ты действительно хочешь удалить это резюме?"
        );

        if (!confirmed) return;

        try {
            await api.delete(`resumes/${resumeId}/`);

            setResumes((prev) =>
                prev.filter((resume) => resume.id !== resumeId)
            );
        } catch (err) {
            alert(
                err.response?.data?.detail ||
                "Не удалось удалить резюме."
            );
        }
    };

    const roleNames = {
        applicant: "Соискатель",
        employer: "Работодатель",
        agency: "Кадровое агентство",
    };

    const applicationStatuses = {
        new: "Новый",
        reviewing: "На рассмотрении",
        invited: "Приглашение на собеседование",
        rejected: "Отказ",
        accepted: "Принят",
    };

    if (loading) {
        return (
            <main className="account-page">
                <div className="account-card">
                    Загрузка личного кабинета...
                </div>
            </main>
        );
    }

    if (error) {
        return (
            <main className="account-page">
                <div className="account-card">
                    <p className="auth-error">{error}</p>
                    <button onClick={handleLogout}>
                        Вернуться ко входу
                    </button>
                </div>
            </main>
        );
    }

    if (!user) return null;

    return (
        <main className="account-page">
            <div className="account-container">

                {/* Информация о пользователе */}
                <section className="account-card">
                    <h1>Личный кабинет</h1>

                    <p className="account-subtitle">
                        Добро пожаловать в Staffly!
                    </p>

                    <div className="account-info">
                        <div className="account-info-item">
                            <span>Имя</span>
                            <strong>
                                {user.first_name || "Не указано"}
                            </strong>
                        </div>

                        <div className="account-info-item">
                            <span>Электронная почта</span>
                            <strong>{user.email}</strong>
                        </div>

                        <div className="account-info-item">
                            <span>Тип аккаунта</span>
                            <strong>
                                {roleNames[user.role] || user.role}
                            </strong>
                        </div>
                    </div>

                    <button
                        className="account-logout"
                        onClick={handleLogout}
                    >
                        Выйти из аккаунта
                    </button>
                </section>

                {/* Раздел соискателя */}
                {user.role === "applicant" && (
                    <>
                        <section className="account-section">
                            <div className="account-section-header">
                                <h2>Мои резюме</h2>

                                <button
                                    onClick={() =>
                                        navigate("/resumes/create")
                                    }
                                >
                                    Создать резюме
                                </button>
                            </div>

                            {resumes.length === 0 ? (
                                <p className="account-empty">
                                    У тебя пока нет резюме.
                                </p>
                            ) : (
                                <div className="account-list">
                                    {resumes.map((resume) => (
                                        <article
                                            className="account-list-card"
                                            key={resume.id}
                                        >
                                            <h3>{resume.title}</h3>

                                            <p>
                                                {resume.description ||
                                                    "Описание не заполнено"}
                                            </p>

                                            <div className="account-list-meta">
                                                <span>
                                                    Опыт:{" "}
                                                    {resume.experience_years ?? 0}{" "}
                                                    лет
                                                </span>

                                                <span>
                                                    Зарплата:{" "}
                                                    {resume.expected_salary
                                                        ? `${Number(
                                                            resume.expected_salary
                                                        ).toLocaleString("ru-RU")} ₽`
                                                        : "Не указана"}
                                                </span>

                                                <span>
                                                    {resume.is_active
                                                        ? "Активно"
                                                        : "Неактивно"}
                                                </span>
                                            </div>

                                            <div className="account-resume-actions">
                                                <button
                                                    type="button"
                                                    className="account-edit-button"
                                                    onClick={() =>
                                                        navigate(`/resumes/${resume.id}/edit`)
                                                    }
                                                >
                                                    Редактировать
                                                </button>

                                                <button
                                                    type="button"
                                                    className="account-delete-button"
                                                    onClick={() =>
                                                        handleDeleteResume(resume.id)
                                                    }
                                                >
                                                    Удалить
                                                </button>
                                            </div>
                                        </article>
                                    ))}
                                </div>
                            )}
                        </section>

                        {/* Мои отклики */}
                        <section className="account-section">
                            <h2>Мои отклики</h2>

                            {applications.length === 0 ? (
                                <p className="account-empty">
                                    Ты пока не откликался на вакансии.
                                </p>
                            ) : (
                                <div className="account-list">
                                    {applications.map((application) => (
                                        <article
                                            className="account-list-card"
                                            key={application.id}
                                        >
                                            <h3>
                                                {application.vacancy_title}
                                            </h3>

                                            <p>
                                                Статус:{" "}
                                                {applicationStatuses[
                                                    application.status
                                                ] || application.status}
                                            </p>

                                            <span className="account-date">
                                                {new Date(
                                                    application.created_at
                                                ).toLocaleDateString("ru-RU")}
                                            </span>
                                        </article>
                                    ))}
                                </div>
                            )}
                        </section>
                    </>
                )}
            </div>
        </main>
    );
}

export default AccountPage;

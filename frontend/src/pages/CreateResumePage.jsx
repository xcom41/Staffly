import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
    getCities,
    getIndustries,
    getSpecializations,
    getWorkFormats,
    createResume,
} from "../services/auth";

function CreateResumePage() {
    const navigate = useNavigate();

    const [cities, setCities] = useState([]);
    const [industries, setIndustries] = useState([]);
    const [specializations, setSpecializations] = useState([]);
    const [workFormats, setWorkFormats] = useState([]);

    const [form, setForm] = useState({
        title: "",
        description: "",
        city: "",
        expected_salary: "",
        experience_years: "0",
        specialization: "",
        work_format: "",
        is_active: true,
    });

    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [error, setError] = useState("");

    useEffect(() => {
        const loadDirectories = async () => {
            try {
                const [
                    citiesData,
                    industriesData,
                    workFormatsData,
                ] = await Promise.all([
                    getCities(),
                    getIndustries(),
                    getWorkFormats(),
                ]);

                setCities(citiesData);
                setIndustries(industriesData);
                setWorkFormats(workFormatsData);
            } catch (err) {
                setError("Не удалось загрузить справочники.");
            } finally {
                setLoading(false);
            }
        };

        loadDirectories();
    }, []);

    const handleChange = async (event) => {
        const { name, value } = event.target;

        setForm((prev) => ({
            ...prev,
            [name]: value,
            ...(name === "industry" ? { specialization: "" } : {}),
        }));

        if (name === "industry") {
            try {
                const data = await getSpecializations(value);
                setSpecializations(data);
            } catch (err) {
                setError("Не удалось загрузить специализации.");
            }
        }
    };

    const handleSubmit = async (event) => {
        event.preventDefault();
        setError("");

        const token = localStorage.getItem("access_token");

        if (!token) {
            navigate("/login");
            return;
        }

        const resumeData = {
            title: form.title,
            description: form.description,
            city: Number(form.city),
            expected_salary: form.expected_salary
                ? Number(form.expected_salary)
                : null,
            experience_years: Number(form.experience_years),
            specialization: Number(form.specialization),
            work_format: Number(form.work_format),
            is_active: form.is_active,
        };

        try {
            setSaving(true);
            await createResume(resumeData);
            navigate("/account");
        } catch (err) {
            const data = err.response?.data;

            if (data && typeof data === "object") {
                const messages = Object.entries(data)
                    .map(([field, value]) => {
                        const text = Array.isArray(value)
                            ? value.join(", ")
                            : String(value);

                        return `${field}: ${text}`;
                    })
                    .join("; ");

                setError(messages || "Не удалось создать резюме.");
            } else {
                setError("Не удалось создать резюме.");
            }
        } finally {
            setSaving(false);
        }
    };

    if (loading) {
        return (
            <main className="resume-form-page">
                <div className="resume-form-card">
                    Загрузка справочников...
                </div>
            </main>
        );
    }

    return (
        <main className="resume-form-page">
            <section className="resume-form-card">
                <h1>Создание резюме</h1>
                <p className="resume-form-subtitle">
                    Расскажите работодателям о себе и своём опыте
                </p>

                {error && (
                    <div className="auth-error">
                        {error}
                    </div>
                )}

                <form onSubmit={handleSubmit}>
                    <label>
                        Желаемая должность
                        <input
                            type="text"
                            name="title"
                            value={form.title}
                            onChange={handleChange}
                            placeholder="Например, Frontend-разработчик"
                            maxLength="255"
                            required
                        />
                    </label>

                    <label>
                        О себе и опыт работы
                        <textarea
                            name="description"
                            value={form.description}
                            onChange={handleChange}
                            placeholder="Расскажите о своих навыках и опыте..."
                            rows="6"
                            required
                        />
                    </label>

                    <label>
                        Город
                        <select
                            name="city"
                            value={form.city}
                            onChange={handleChange}
                            required
                        >
                            <option value="">Выберите город</option>
                            {cities.map((city) => (
                                <option key={city.id} value={city.id}>
                                    {city.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Отрасль
                        <select
                            name="industry"
                            value={form.industry || ""}
                            onChange={handleChange}
                            required
                        >
                            <option value="">Выберите отрасль</option>
                            {industries.map((industry) => (
                                <option
                                    key={industry.id}
                                    value={industry.id}
                                >
                                    {industry.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Специализация
                        <select
                            name="specialization"
                            value={form.specialization}
                            onChange={handleChange}
                            required
                            disabled={!form.industry}
                        >
                            <option value="">
                                {form.industry
                                    ? "Выберите специализацию"
                                    : "Сначала выберите отрасль"}
                            </option>
                            {specializations.map((specialization) => (
                                <option
                                    key={specialization.id}
                                    value={specialization.id}
                                >
                                    {specialization.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Формат работы
                        <select
                            name="work_format"
                            value={form.work_format}
                            onChange={handleChange}
                            required
                        >
                            <option value="">Выберите формат</option>
                            {workFormats.map((format) => (
                                <option key={format.id} value={format.id}>
                                    {format.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Опыт работы (лет)
                        <input
                            type="number"
                            name="experience_years"
                            min="0"
                            max="100"
                            value={form.experience_years}
                            onChange={handleChange}
                            required
                        />
                    </label>

                    <label>
                        Желаемая зарплата
                        <input
                            type="number"
                            name="expected_salary"
                            min="0"
                            value={form.expected_salary}
                            onChange={handleChange}
                            placeholder="Например, 100000"
                        />
                    </label>

                    <label className="resume-active-label">
                        <input
                            type="checkbox"
                            checked={form.is_active}
                            onChange={(event) =>
                                setForm((prev) => ({
                                    ...prev,
                                    is_active: event.target.checked,
                                }))
                            }
                        />
                        Показывать резюме работодателям
                    </label>

                    <div className="resume-form-actions">
                        <button
                            type="button"
                            className="resume-cancel-button"
                            onClick={() => navigate("/account")}
                        >
                            Отмена
                        </button>

                        <button
                            type="submit"
                            className="resume-submit-button"
                            disabled={saving}
                        >
                            {saving ? "Сохранение..." : "Создать резюме"}
                        </button>
                    </div>
                </form>
            </section>
        </main>
    );
}

export default CreateResumePage;

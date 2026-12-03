import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import api from "../services/api";
import {
    getCities,
    getIndustries,
    getSpecializations,
    getWorkFormats,
    createResume,
} from "../services/auth";

function CreateResumePage() {
    const navigate = useNavigate();
    const { id } = useParams();

    const isEditMode = Boolean(id);

    const [cities, setCities] = useState([]);
    const [industries, setIndustries] = useState([]);
    const [specializations, setSpecializations] = useState([]);
    const [workFormats, setWorkFormats] = useState([]);

    const [form, setForm] = useState({
        title: "",
        description: "",
        city: "",
        industry: "",
        specialization: "",
        work_format: "",
        experience_years: "0",
        expected_salary: "",
        is_active: true,
    });

    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [error, setError] = useState("");

    useEffect(() => {
        const loadData = async () => {
            try {
                const [
                    citiesData,
                    industriesData,
                    specializationsData,
                    workFormatsData,
                ] = await Promise.all([
                    getCities(),
                    getIndustries(),
                    getSpecializations(),
                    getWorkFormats(),
                ]);

                setCities(citiesData);
                setIndustries(industriesData);
                setSpecializations(specializationsData);
                setWorkFormats(workFormatsData);

                if (isEditMode) {
                    const response = await api.get(`resumes/${id}/`);
                    const resume = response.data;

                    const selectedSpecialization =
                        specializationsData.find(
                            (item) =>
                                String(item.id) ===
                                String(resume.specialization)
                        );

                    const industryValue =
                        selectedSpecialization?.industry;

                    setForm({
                        title: resume.title || "",
                        description: resume.description || "",
                        city: resume.city
                            ? String(resume.city)
                            : "",
                        industry: industryValue
                            ? String(
                                typeof industryValue === "object"
                                    ? industryValue.id
                                    : industryValue
                            )
                            : "",
                        specialization: resume.specialization
                            ? String(resume.specialization)
                            : "",
                        work_format: resume.work_format
                            ? String(resume.work_format)
                            : "",
                        experience_years: String(
                            resume.experience_years ?? 0
                        ),
                        expected_salary:
                            resume.expected_salary ?? "",
                        is_active: resume.is_active,
                    });
                }
            } catch (err) {
                console.error(err);
                setError(
                    isEditMode
                        ? "Не удалось загрузить резюме."
                        : "Не удалось загрузить справочники."
                );
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, [id, isEditMode]);

    const handleChange = (event) => {
        const { name, value, type, checked } = event.target;

        setForm((prev) => ({
            ...prev,
            [name]: type === "checkbox" ? checked : value,
        }));

        if (name === "industry") {
            setForm((prev) => ({
                ...prev,
                industry: value,
                specialization: "",
            }));
        }
    };

    const filteredSpecializations = specializations.filter(
        (item) => {
            if (!form.industry) return true;

            const industryId =
                typeof item.industry === "object"
                    ? item.industry?.id
                    : item.industry;

            return String(industryId) === String(form.industry);
        }
    );

    const handleSubmit = async (event) => {
        event.preventDefault();
        setError("");
        setSaving(true);

        try {
            const resumeData = {
                title: form.title.trim(),
                description: form.description.trim(),
                city: Number(form.city),
                specialization: Number(form.specialization),
                work_format: Number(form.work_format),
                experience_years: Number(form.experience_years),
                expected_salary: form.expected_salary
                    ? Number(form.expected_salary)
                    : null,
                is_active: form.is_active,
            };

            if (isEditMode) {
                await api.patch(`resumes/${id}/`, resumeData);
            } else {
                await createResume(resumeData);
            }

            navigate("/account");
        } catch (err) {
            console.error(err);

            const responseData = err.response?.data;

            if (responseData && typeof responseData === "object") {
                const messages = Object.entries(responseData)
                    .map(([field, messages]) => {
                        const text = Array.isArray(messages)
                            ? messages.join(" ")
                            : String(messages);

                        return `${field}: ${text}`;
                    })
                    .join("\n");

                setError(messages || "Не удалось сохранить резюме.");
            } else {
                setError("Не удалось сохранить резюме.");
            }
        } finally {
            setSaving(false);
        }
    };

    if (loading) {
        return (
            <main className="resume-form-page">
                <div className="resume-form-card">
                    Загрузка...
                </div>
            </main>
        );
    }

    return (
        <main className="resume-form-page">
            <section className="resume-form-card">
                <h1>
                    {isEditMode
                        ? "Редактирование резюме"
                        : "Создание резюме"}
                </h1>

                <p className="resume-form-subtitle">
                    {isEditMode
                        ? "Измени информацию о себе и сохрани обновлённое резюме."
                        : "Заполни информацию о себе, чтобы работодатели могли найти тебя."}
                </p>

                {error && (
                    <div className="auth-error">
                        {error}
                    </div>
                )}

                <form onSubmit={handleSubmit}>
                    <label>
                        Название резюме
                        <input
                            type="text"
                            name="title"
                            value={form.title}
                            onChange={handleChange}
                            placeholder="Например, Frontend-разработчик"
                            required
                        />
                    </label>

                    <label>
                        О себе
                        <textarea
                            name="description"
                            value={form.description}
                            onChange={handleChange}
                            placeholder="Расскажи о своих навыках и опыте..."
                            rows="5"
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
                            <option value="">Выбери город</option>

                            {cities.map((city) => (
                                <option
                                    key={city.id}
                                    value={city.id}
                                >
                                    {city.name}
                                </option>
                            ))}
                        </select>
                    </label>

                    <label>
                        Сфера деятельности
                        <select
                            name="industry"
                            value={form.industry}
                            onChange={handleChange}
                        >
                            <option value="">
                                Выбери сферу деятельности
                            </option>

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
                        >
                            <option value="">
                                Выбери специализацию
                            </option>

                            {filteredSpecializations.map((item) => (
                                <option
                                    key={item.id}
                                    value={item.id}
                                >
                                    {item.name}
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
                            <option value="">
                                Выбери формат работы
                            </option>

                            {workFormats.map((item) => (
                                <option
                                    key={item.id}
                                    value={item.id}
                                >
                                    {item.name}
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
                            value={form.experience_years}
                            onChange={handleChange}
                            required
                        />
                    </label>

                    <label>
                        Желаемая зарплата (₽)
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
                            name="is_active"
                            checked={form.is_active}
                            onChange={handleChange}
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
                            {saving
                                ? "Сохранение..."
                                : isEditMode
                                    ? "Сохранить изменения"
                                    : "Создать резюме"}
                        </button>
                    </div>
                </form>
            </section>
        </main>
    );
}

export default CreateResumePage;

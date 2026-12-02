import React, { useState } from "react";

function ContactsPage() {
    const [form, setForm] = useState({
        name: "",
        email: "",
        message: ""
    });

    const [submitted, setSubmitted] = useState(false);

    const handleChange = (event) => {
        setForm({
            ...form,
            [event.target.name]: event.target.value
        });
        setSubmitted(false);
    };

    const handleSubmit = (event) => {
        event.preventDefault();
        setSubmitted(true);

        setForm({
            name: "",
            email: "",
            message: ""
        });
    };

    return (
        <main className="contacts-main">
            <h1 className="page-title">Контакты</h1>

            <section className="welcome-card contacts-intro">
                <h2>Свяжитесь с нами</h2>
                <p className="welcome-description">
                    Остались вопросы по работе платформы Staffly?
                    Мы будем рады помочь.
                </p>
            </section>

            <div className="contacts-layout">
                <section className="contacts-info">
                    <h2>Наши контакты</h2>

                    <div className="contact-item">
                        <span className="contact-label">Название</span>
                        <p>Кадровое агентство Staffly</p>
                    </div>

                    <div className="contact-item">
                        <span className="contact-label">Электронная почта</span>
                        <p>info@staffly.ru</p>
                    </div>

                    <div className="contact-item">
                        <span className="contact-label">Режим работы</span>
                        <p>Понедельник — пятница, 9:00–18:00</p>
                    </div>
                </section>

                <section className="contacts-form-card">
                    <h2>Напишите нам</h2>

                    <form onSubmit={handleSubmit}>
                        <label>
                            Ваше имя
                            <input
                                type="text"
                                name="name"
                                value={form.name}
                                onChange={handleChange}
                                placeholder="Введите имя"
                                required
                            />
                        </label>

                        <label>
                            Электронная почта
                            <input
                                type="email"
                                name="email"
                                value={form.email}
                                onChange={handleChange}
                                placeholder="example@mail.com"
                                required
                            />
                        </label>

                        <label>
                            Сообщение
                            <textarea
                                name="message"
                                value={form.message}
                                onChange={handleChange}
                                placeholder="Введите ваше сообщение"
                                rows="5"
                                required
                            />
                        </label>

                        <button type="submit" className="contact-submit">
                            Отправить сообщение
                        </button>

                        {submitted && (
                            <p className="contact-success">
                                Форма заполнена и отправлена.
                            </p>
                        )}
                    </form>
                </section>
            </div>
        </main>
    );
}

export default ContactsPage;

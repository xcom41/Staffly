import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Header from "./components/Header";
import HomePage from "./pages/HomePage";
import VacanciesPage from "./pages/VacanciesPage";
import ResumesPage from "./pages/ResumesPage";
import AboutPage from "./pages/AboutPage";
import ContactsPage from "./pages/ContactsPage";
import LoginPage from "./pages/LoginPage";
import RegisterPage from "./pages/RegisterPage";
import AccountPage from "./pages/AccountPage";
import CreateResumePage from "./pages/CreateResumePage";
import ResumeDetailPage from "./pages/ResumeDetailPage";

import "./styles.css";

function App() {
    return (
        <BrowserRouter>
            <Header />

            <Routes>
                <Route path="/" element={<HomePage />} />
                <Route path="/vacancies" element={<VacanciesPage />} />
                <Route path="/resumes" element={<ResumesPage />} />
                <Route path="/about" element={<AboutPage />} />
                <Route path="/contacts" element={<ContactsPage />} />
                <Route path="/login" element={<LoginPage />} />
                <Route path="/register" element={<RegisterPage />} />
                <Route path="/account" element={<AccountPage />} />
                <Route path="/resumes/create" element={<CreateResumePage />} />
                <Route path="/resumes/:id/edit"element={<CreateResumePage />}/>
                <Route path="/resumes/:id" element={<ResumeDetailPage />} />
            </Routes>
        </BrowserRouter>
    );
}

export default App;

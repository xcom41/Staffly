import api from "./api";

export const login = async (email, password) => {
    const response = await api.post("login/", {
        email,
        password
    });

    localStorage.setItem("access_token", response.data.access);
    localStorage.setItem("refresh_token", response.data.refresh);

    return response.data;
};

const saveTokens = (data) => {
    if (data.access) {
        localStorage.setItem("access_token", data.access);
    }

    if (data.refresh) {
        localStorage.setItem("refresh_token", data.refresh);
    }
};

export const registerApplicant = async (userData) => {
    const response = await api.post("register/applicant/", userData);
    saveTokens(response.data);
    return response.data;
};

export const registerEmployer = async (userData) => {
    const response = await api.post("register/employer/", userData);
    saveTokens(response.data);
    return response.data;
};

export const getCurrentUser = async () => {
    const response = await api.get("me/");
    return response.data;
};

export const logout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
};


export const getMyResumes = async () => {
    const response = await api.get("resumes/");
    const data = response.data;

    return Array.isArray(data) ? data : data.results || [];
};

export const getMyApplications = async () => {
    const response = await api.get("applications/");
    const data = response.data;

    return Array.isArray(data) ? data : data.results || [];
};


export const getCities = async () => {
    const response = await api.get("cities/");
    const data = response.data;
    return Array.isArray(data) ? data : data.results || [];
};

export const getIndustries = async () => {
    const response = await api.get("industries/");
    const data = response.data;
    return Array.isArray(data) ? data : data.results || [];
};

export const getSpecializations = async (industryId) => {
    const response = await api.get("specializations/", {
        params: industryId ? { industry: industryId } : {},
    });

    const data = response.data;
    return Array.isArray(data) ? data : data.results || [];
};

export const getWorkFormats = async () => {
    const response = await api.get("work-formats/");
    const data = response.data;
    return Array.isArray(data) ? data : data.results || [];
};

export const createResume = async (resumeData) => {
    const response = await api.post("resumes/", resumeData);
    return response.data;
};


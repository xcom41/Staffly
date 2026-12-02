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

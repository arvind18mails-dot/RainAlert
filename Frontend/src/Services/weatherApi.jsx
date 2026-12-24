import axios from "axios";

const API_BASE_URL = (
    process.env.REACT_APP_API_URL || "https://rainalert-1-6pcm.onrender.com"
).replace(/\/+$/, "");

const weatherApi = axios.create({
    baseURL: API_BASE_URL,
    timeout: 60000,
    headers: {
        "Content-Type": "application/json",
    },
});

export const getWeather = (city) => {
    return weatherApi.get("/weather", {
        params: {
            city: city.trim(),
        },
    });
};

export const getForecast = (city) => {
    return weatherApi.get("/forecast", {
        params: {
            city: city.trim(),
        },
    });
};

export const getRainAlert = (city) => {
    return weatherApi.get("/rain-alert", {
        params: {
            city: city.trim(),
        },
    });
};

export const saveUser = (userData) => {
    return weatherApi.post("/save-user", userData);
};

export default weatherApi;
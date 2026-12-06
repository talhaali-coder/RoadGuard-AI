
import axios from "axios";

const api = axios.create({
    baseURL: "http://127.0.0.1:8000",
    timeout: 120000
});

export const analyzeRoadImage = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await api.post(
        "/api/analysis/image",
        formData
    );

    return response.data;
};

export default api;

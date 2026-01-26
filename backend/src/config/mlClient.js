import axios from 'axios';
import FormData from 'form-data';
import fs from 'fs';
import dotenv from 'dotenv';

dotenv.config();

const ML_SERVICE_URL = process.env.ML_SERVICE_URL || "http://127.0.0.1:8000/match";

export const callMLService = async (filePath, jobDescription) => {
    const form = new FormData();
    form.append('resume', fs.createReadStream(filePath));
    form.append('job_description', jobDescription);

    const response = await axios.post(ML_SERVICE_URL, form, {
        headers: {
            ...form.getHeaders(),
        },
    });

    return response.data;
};
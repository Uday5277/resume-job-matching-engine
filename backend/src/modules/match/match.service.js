import { callMLService } from '../../config/mlClient.js';
import client from '../../config/redis.js';
import crypto from 'crypto';
import fs from 'fs';

const generateCacheKey = (resumeText, jobDescription) => {
    const combined = `${resumeText}_${jobDescription}`;
    return `match:${crypto.createHash('sha256').update(combined).digest('hex')}`;
};

export const processMatch = async (file, jobDescription) => {
    let resumeText = "";
    try {
        
        const fileBuffer = fs.readFileSync(file.path);
        const fileHash = crypto.createHash('md5').update(fileBuffer).digest('hex');
        const cacheKey = `match:${fileHash}:${crypto.createHash('md5').update(jobDescription).digest('hex')}`;

        try {
            const cachedResult = await client.get(cacheKey);
            if (cachedResult) {
                console.log("🚀 Cache Hit! Serving from Redis");
                if (fs.existsSync(file.path)) fs.unlinkSync(file.path); 
                return JSON.parse(cachedResult);
            }
        } catch (err) {
            console.error("Redis Read Error (Skipping Cache):", err);
        }

        console.log("☁️ Cache Miss. Calling ML Service...");
        const mlResult = await callMLService(file.path, jobDescription);

        try {
            await client.setEx(cacheKey, 900, JSON.stringify(mlResult)); 
        } catch (err) {
            console.error("Redis Write Error:", err);
        }

        if (fs.existsSync(file.path)) fs.unlinkSync(file.path);

        return mlResult;

    } catch (error) {
        if (fs.existsSync(file.path)) fs.unlinkSync(file.path);
        throw error;
    }
};
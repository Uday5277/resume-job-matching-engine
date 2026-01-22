import { callMLService } from '../../config/mlClient.js';
import fs from 'fs';

/**
 * Business logic for processing a match
 * @param {Object} file 
 * @param {string} jobDescription
 */
export const processMatch = async (file, jobDescription) => {
    try {
        const mlResult = await callMLService(file.path, jobDescription);

        if (fs.existsSync(file.path)) {
            fs.unlinkSync(file.path);
        }

        return mlResult;
    } catch (error) {
        console.error("Service Error in processMatch:", error.message);
        throw new Error("ML_SERVICE_FAILURE");
    }
};
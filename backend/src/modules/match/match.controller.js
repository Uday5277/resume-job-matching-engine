import { processMatch } from './match.service.js';

export const handleMatchRequest = async (req, res) => {
    try {
        const { file } = req;
        const { job_description } = req.body;

        if (!file) {
            return res.status(400).json({ success: false, message: "Resume PDF is required." });
        }
        if (!job_description || job_description.length < 10) {
            return res.status(400).json({ success: false, message: "A valid job description is required." });
        }

        const result = await processMatch(file, job_description);

        return res.status(200).json({
            success: true,
            data: result
        });

    } catch (error) {
        if (error.message === "ML_SERVICE_FAILURE") {
            return res.status(503).json({ success: false, message: "ML Engine is currently unavailable." });
        }
        return res.status(500).json({ success: false, message: "Internal Server Error." });
    }
};
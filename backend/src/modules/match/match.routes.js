import express from 'express';
import upload from '../../middleware/upload.middleware.js';
import { handleMatchRequest } from './match.controller.js';

const router = express.Router();

router.post('/', upload.single('resume'), handleMatchRequest);

export default router;
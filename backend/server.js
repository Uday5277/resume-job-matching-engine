import express from 'express';
import cors from 'cors';
import matchRoutes from './src/modules/match/match.routes.js';

const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

app.use('/api/match', matchRoutes);

app.get('/health', (req, res) => res.json({ status: "ok" }));

app.listen(PORT, () => console.log(`Backend running on port ${PORT}`));
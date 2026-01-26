import { createClient } from 'redis';
import dotenv from 'dotenv';

dotenv.config();

const redis_url = process.env.REDIS_URL || 'redis://default:lGFH3aKlWB4ALpCceeTJkSNccSrQB0Ly@redis-13632.c12.us-east-1-4.ec2.cloud.redislabs.com:13632'
const client = createClient({
    url:redis_url
});

client.on('error', err => console.log('Redis Client Error', err));
client.on('ready', () => console.log('Redis Client Ready!'));

(async () => {
    try {
        await client.connect();
    } catch (err) {
        console.error('Initial Redis Connection Error:', err);
    }
})();

export default client;
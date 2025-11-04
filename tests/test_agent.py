import asyncio
from httpx import AsyncClient
from backend.main import app


async def test_root():
    async with AsyncClient(app=app, base_url='http://test') as ac:
        r = await ac.get('/')
        assert r.status_code == 200


async def test_ask():
    async with AsyncClient(app=app, base_url='http://test') as ac:
        payload = {"user_id": "user1", "message": "What insurance do you accept?"}
        r = await ac.post('/api/chat/ask', json=payload)
        assert r.status_code == 200
        data = r.json()
        assert 'answer' in data


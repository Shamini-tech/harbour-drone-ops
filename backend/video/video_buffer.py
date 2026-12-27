# backend/video/video_buffer.py
"""
Simple asyncio Queue buffer for frames. Frame is base64 string.
When the buffer is full, the oldest frame is dropped.
"""
import asyncio


class VideoBuffer:
    def __init__(self, maxsize=64):
        self.q = asyncio.Queue(maxsize=maxsize)

    async def push(self, frame_b64):
        if self.q.full():
            self.q.get_nowait()
        self.q.put_nowait(frame_b64)

    async def get(self):
        return await self.q.get()

    def empty(self):
        return self.q.empty()

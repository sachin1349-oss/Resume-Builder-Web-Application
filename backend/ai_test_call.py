import asyncio, importlib, sys
sys.path.append(r'D:\AI_RESUME_BUILDER\AI_Resume_Builder')
ai = importlib.import_module('backend.ai_service')
print('LLM_ENABLED:', getattr(ai, 'LLM_ENABLED', None))

async def t():
    res = await ai.analyze_ats('Experienced software engineer with Python and FastAPI', '')
    print('RES:', res)

if __name__ == '__main__':
    asyncio.run(t())

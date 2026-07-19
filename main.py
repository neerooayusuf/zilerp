from fastapi import FastAPI

app = FastAPI(title='ZilERP')

@app.get('/')
async def root():
    return {'status': 'operationalhaha'}

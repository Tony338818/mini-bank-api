from fastapi import FastAPI
from .routes.auth import router as auth_router
from .routes.accounts import router as acct_router

app = FastAPI(
    title='Mini Bank App',
    description='A simplified fintech backend inspired by Revolut.',
    version=0.1
)

app.include_router(auth_router)
app.include_router(acct_router)


@app.get('/')
def root():
    return {'Name':'My name is tony'}

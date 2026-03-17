from fastapi import FastAPI
import random

app = FastAPI()

# Dummy function (replace later with your real bot logic)
def get_spread():
    coins = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]
    return {
        "symbol": random.choice(coins),
        "spread": round(random.uniform(0.1, 2.0), 2),
        "funding_rate": round(random.uniform(-0.05, 0.05), 4)
    }

@app.get("/")
def home():
    return {"message": "Crypto Arbitrage API Running 🚀"}

@app.get("/spread")
def spread():
    return get_spread()
# Lightweight FastAPI model server stub with a dummy predictor.
# Replace with real HF model loading when ready.
from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class Item(BaseModel):
    text: str

@app.post("/predict")
def predict(item: Item):
    # Dummy heuristic: positive if contains 'love' or 'fantastic', negative if 'terrible' or 'disappointed'
    txt = item.text.lower() if item.text else ""
    if any(w in txt for w in ['love','fantastic','great','awesome']):
        label = 'POSITIVE'
    elif any(w in txt for w in ['terrible','disappointed','bad','hate']):
        label = 'NEGATIVE'
    else:
        label = random.choice(['NEUTRAL','POSITIVE','NEGATIVE'])
    return {"label": label, "score": 0.9}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

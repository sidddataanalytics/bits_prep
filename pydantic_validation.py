from pydantic import BaseModel, ValidationError, validator, Field
class Trade(BaseModel):
    id: int
    symbol: str
    quantity: int
    price: float
    
t= Trade(id=1, symbol='AAPL', quantity=10, price=150.0) 
print(t)  # Output: id=1 symbol='AAPL' quantity=10 price=150.0
print(t.id)  # Output: 1
print(t.id+1)
print(t.model_dump())  # Output: {'id': 1, 'symbol': 'AAPL', 'quantity': 10, 'price': 150.0}
    
class Answer(BaseModel):
    answer: str
    sources: list[str]
    confidence: float = Field(ge=0, le=1)


good = '{"answer": "LCR is a liquidity ratio.", "sources": ["BCBS 238"], "confidence": 0.8}'
bad = '{"answer": "LCR is a liquidity ratio.", "sources": [], "confidence": 1.7}'
print(Answer.model_validate_json(good))
try:
    Answer.model_validate_json(bad)
except ValidationError as exc:
    print("Rejected:", exc.errors()[0]["loc"], exc.errors()[0]["msg"])

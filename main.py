from src.portfolio.portfolio_loader import load_portfolio
from src.prediction.horizon_predictor import predict_horizons

p = load_portfolio()
print(predict_horizons(p))

import pandas as pd
from prophet import Prophet
import logging

logger = logging.getLogger(__name__)

class DemandForecaster:
    def __init__(self, yearly_seasonality=True, weekly_seasonality=True):
        self.model = Prophet(
            yearly_seasonality=yearly_seasonality,
            weekly_seasonality=weekly_seasonality,
            daily_seasonality=False,
            interval_width=0.95
        )

    def train_and_predict(self, historical_data: pd.DataFrame, forecast_days: int = 7) -> pd.DataFrame:
        try:
            self.model.fit(historical_data)
            future = self.model.make_future_dataframe(periods=forecast_days)
            forecast = self.model.predict(future)
            future_forecast = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(forecast_days)
            return future_forecast
        except Exception as e:
            logger.error(f"Prophet forecasting failed: {str(e)}")
            raise

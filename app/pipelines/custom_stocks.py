# Custom stock 
from app.pipelines.core_pipeline import process_single_stock
from app.data_processing.Volatility_Making_the_big_data_frame import (Null_cleaner , returns_calculation, rolling_vol, EMA_calculator, momentum_Calculator, volume_ratio_calculator , lagged_volatility_calculator , future_volatility_calculator)

def custom_stock_pipeline(df):
    df = Null_cleaner(df) # This has run properly in the custom stocks
    print("NUlls have been cleaned")
    df = returns_calculation(df,1) 
    print("Returns are done")
    df = rolling_vol(df,1)
    print("Rolling vol is done")
    df = EMA_calculator(df,1)
    print("EMA is done")
    df = momentum_Calculator(df,1)
    print("Momentum is done")
    df = volume_ratio_calculator(df,1)
    print("Volume ratio is done")
    df = lagged_volatility_calculator(df,1)
    print("Lagged volatility is done")
    df = future_volatility_calculator(df,1)
    print("\nDone feature engineering\n")
    result = process_single_stock(df)
    print("pipeline result" , result)
    print("Type of result" , type(result))
    return result


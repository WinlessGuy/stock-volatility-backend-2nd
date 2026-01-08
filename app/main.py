# main 
from fastapi import FastAPI, UploadFile , File , HTTPException
import pandas as pd
from app.pipelines.top_stocks import top_stocks_pipeline
from app.pipelines.custom_stocks import custom_stock_pipeline
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title = "Stock Volatility Predictor")



#Allowing CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"], 
)






@app.get("/top_stocks")
def get_top_stocks():
    try:
        results = top_stocks_pipeline()
        return  {"Status" : "Success" , "data" : results}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code= 500 , detail = "Unexpected Error")


@app.post("/custom_stocks")
def analyze_custom_stock(file : UploadFile = File(...)):
    try:
        if not file.filename.endswith(".csv"):
            raise HTTPException(status_code= 400 , detail = "Only CSV files are allowed")
        df = pd.read_csv(file.file,index_col = False)
        if df.empty:
            raise HTTPException(status_code= 400 , detail = "File is empty")
        required_cols = ["Open","High","Low","Close","Volume","Ticker_Name"]
        if not all(col in df.columns for col in required_cols):
            raise HTTPException(status_code= 400 , detail = "Missing the required columns")
        result = custom_stock_pipeline(df)
        return {"Status" : "Success" , "data" : result}
    except HTTPException:
        raise
    except Exception as E:
        raise HTTPException(status_code= 500 , detail = "Unknown error in the custom stocks")
    


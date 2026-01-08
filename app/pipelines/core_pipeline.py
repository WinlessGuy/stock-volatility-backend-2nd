# THe core Pipeline
from app.data_processing.Volatility_Making_the_big_data_frame import (Null_cleaner,outlier_handler,fix_volume,skewness_handler)
from app.modeling.Volatility_The_EDA import (split_and_scale,model_maker,prediction_maker, overall_monthly_volatility)
import joblib
import os
import pandas as pd

def process_single_stock(DF):
    DF = Null_cleaner(DF)
    print("Nulls are cleaned now")
    DF = outlier_handler(DF)
    print("outliers are done")
    DF = fix_volume(DF)
    print("Volume is fixed")
    DF = skewness_handler(DF)
    print("Skewness is fixed")
    x_train,x_test,y_train,y_test,scaler = split_and_scale(DF)
    print("Splitting is done")
    #print("Length for trainign",len(x_train) , len(y_train))
    #print("Length for testing" , len(x_test) , len(y_test))
    #print("Anything null in any?? ", x_train.isnull().any() , x_test.isnull().any() , y_train.isnull().any())

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(BASE_DIR, "../../models/rf_volatility_model.pkl")
    model = joblib.load(model_path)
    #model = model_maker(x_train,y_train,len(DF))

    print("Model is made")
    predictions = prediction_maker(model, x_test)
    print("Predictions are made")
    ovr,advice,color = overall_monthly_volatility(predictions)
    obj = {
        "overall_volatility" : float(ovr),
        "advice" : str(advice),
        "color" : str(color)
    }
    return obj


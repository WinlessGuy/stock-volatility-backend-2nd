#Global model
import joblib 
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (r2_score,mean_absolute_error)
import os

def Global_Model():
    import pandas as pd
    DF = pd.read_csv("C:\\Users\\acer\\Desktop\\Proj X 22\\Extra\\FinalDataFrame.csv")
    X = DF.drop(columns = ['Date',"Ticker_Name",'Future Volatility'])
    Y = DF['Future Volatility']
    x_tr,x_ts,y_tr,y_ts = train_test_split(X,Y,test_size= 0.2 , random_state= 42)

    scaler = StandardScaler()
    scaler.fit(x_tr)

    x_tr_scaled = pd.DataFrame(scaler.transform(x_tr) , index = x_tr.index,columns = X.columns)
    x_ts_scaled = pd.DataFrame(scaler.transform(x_ts),index = x_ts.index, columns = X.columns)


    from sklearn.ensemble import RandomForestRegressor
    rf = RandomForestRegressor(
        n_estimators= 200,
        max_depth= 10,
        min_samples_split= 50,
        min_samples_leaf= 25,
        max_features = 0.8,
        bootstrap= True,
        max_samples= 0.8,
        n_jobs= -1,
        random_state= 42

    )
    rf.fit(x_tr_scaled,y_tr)
    y_pred = rf.predict(x_ts_scaled)
    y_train_pred = rf.predict(x_tr_scaled)
    testing_r2 = r2_score(y_ts, y_pred)
    training_r2 = r2_score(y_tr , y_train_pred)
    testing_MAE = mean_absolute_error(y_ts , y_pred)
    training_MAE = mean_absolute_error(y_tr , y_train_pred)
    print(f"Training r2 {training_r2} and the testing r2 {testing_r2}")
    print(f"The training MAE {training_MAE} and the testing MAE {testing_MAE}")
    model_path = "C:\\Users\\acer\\Desktop\\Proj X 22\\models\\rf_volatility_model.pkl"
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(rf , model_path)

def main():
    #Global_Model()
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(BASE_DIR, "../models/rf_volatility_model.pkl")
    model = joblib.load(model_path)
    

if __name__ == "__main__":
    main()
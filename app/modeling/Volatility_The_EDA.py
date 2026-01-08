import pandas as pd

# Which model to use
#Checking for linaer models
#Linearity check -> Pearson and Scatter Plots
def pearson_corr(df):
  import matplotlib.pyplot as plt
  import seaborn as sns
  corr = df.corr(method = 'pearson')
  sns.heatmap(corr, cmap = 'coolwarm' , annot = True , fmt = '.2f')
  plt.show()


# Scatter Plot
def scatter_plots(df):
  import matplotlib.pyplot as plt
  import seaborn as sns
  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      plt.scatter(x = df[i] , y = df['Future Volatility'])
      plt.xlabel(i)
      plt.ylabel("Future Volatility")
      plt.figure(figsize = (6,4))
      plt.show()


#Scaling
# We have non numeric columns as well
def split_and_scale(DF):
  from sklearn.model_selection import train_test_split
  import pandas as pd
  X = DF.drop(columns= ["Date" , "Ticker_Name","Future Volatility"])
  Y = DF['Future Volatility']
  x_train,x_test,y_train,y_test = train_test_split(X,Y, test_size = 0.2 , shuffle= False)
  from sklearn.preprocessing import StandardScaler
  scaler = StandardScaler()
  scaler.fit(x_train)
  x_train_scaled = pd.DataFrame(scaler.transform(x_train), columns = x_train.columns , index = x_train.index)
  x_test_scaled = pd.DataFrame(scaler.transform(x_test) , columns = x_test.columns , index = x_test.index)
  return x_train_scaled,x_test_scaled,y_train,y_test,scaler



# Making and training the model
def model_maker(x_train, y_train, length=0):
    from sklearn.ensemble import RandomForestRegressor

    # Choose hyperparameters by dataset size
    if length <= 50:
        n_estimators = 15
        max_depth = None
        min_samples_split = 2
        min_samples_leaf = 1
        max_features = 0.8
        bootstrap = True
        max_samples = None
    elif length <= 200:
        n_estimators = 50
        max_depth = 5
        min_samples_split = 5
        min_samples_leaf = 2
        max_features = 0.8
        bootstrap = True
        max_samples = 0.7
    elif length <= 500:
        n_estimators = 100
        max_depth = 10
        min_samples_split = 10
        min_samples_leaf = 7
        max_features = 0.8
        bootstrap = True
        max_samples = 0.8
    else:
        n_estimators = 200
        max_depth = 10
        min_samples_split = 50
        min_samples_leaf = 25
        max_features = 0.8
        bootstrap = True
        max_samples = 0.8

    # Safety: ensure min_samples_* <= number of rows
    min_samples_split = min(min_samples_split, max(2, length // 2))
    min_samples_leaf = min(min_samples_leaf, max(1, length // 4))
    n_samples = len(x_train)

    # Create and fit model
    rf = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_split=min_samples_split,
        min_samples_leaf=min_samples_leaf,
        max_features=max_features,
        bootstrap=bootstrap,
        max_samples=max_samples,
        n_jobs=-1,
        random_state=42
    )

   # print(f"Fitting RF: n_estimators={n_estimators}, min_samples_split={min_samples_split}, min_samples_leaf={min_samples_leaf}")
   # print(f"x_train shape: {x_train.shape}, y_train shape: {y_train.shape}")

    rf.fit(x_train, y_train)
    return rf



# Making the predictions
# Making the predictions now
def prediction_maker(model,x_test):
  y_pred = model.predict(x_test)
  return y_pred



# Predictions on the training data
def prediction_maker_on_training(model,x_train):
  return model.predict(x_train)



# R2 Score
def r2(y_test,y_train,y_pred,y_train_pred):
  from sklearn.metrics import r2_score
  r2_testing = r2_score(y_test , y_pred)
  print("r2 on testing ",r2_testing)
  r2_training = r2_score(y_train , y_train_pred)
  print("r2 on training" , r2_training)



#MAE
def MAE(y_test,y_train,y_pred,y_train_pred):
  from sklearn.metrics import mean_absolute_error
  test_mae = mean_absolute_error(y_test , y_pred)
  train_mae = mean_absolute_error(y_train , y_train_pred)
  print(f"The testing MAE {test_mae}")



#Plot for predicted vs actual
def predVSactual(y_test,y_pred):
  import matplotlib.pyplot as plt
  import seaborn as sns
  plt.scatter(y_test , y_pred)
  plt.plot([y_test.min() , y_test.max()],[y_test.min(),y_test.max()] , 'r--')
  plt.xlabel("The actual points")
  plt.ylabel("The predicted points")
  plt.title("Predicted vs actual")
  plt.show()




#Volatility for the next month
def overall_monthly_volatility(predictions):
  import numpy as np
  ovr = np.mean(predictions) * np.sqrt(22) # There are 22 days in one month for the stock market
  advice = ""
  color = ""
  #amt = 0
  if ovr <= 0.03:
    advice = "Invest 80% or more"
    color = "Dark Green"
  elif ovr <= 0.06:
    #amt = 0.60
    advice = "Invest 50 to 80%"
    color = "Light Green"
  elif ovr <= 0.10:
    #amt = 0.35
    advice = "Invest 20 to 45%"
    color = "Orange"
  else:
    #amt = 0.10
    advice = "Invest less than 10%"
    color = "Red"
  return ovr , advice, color



def main():
  DF  = pd.read_csv("C:\\Users\\acer\\Desktop\\Proj X 22\\Extra\\FinalDataFrame.csv")
  print(DF.shape)

  pearson_corr(DF[['Close', 'High', 'Low', 'Open', 'Volume','Returns', 'Rolling Volatility', 'EMA', 'Momentum', 'Volume Ratio',
       'Future Volatility']])
  scatter_plots(DF)       
  # Linear models can not be used because there is minor linear relationship among the features and the target
  x_train,x_test, y_train,y_test,scaler = split_and_scale(DF)
  rf = model_maker(x_train,y_train)
  y_pred = prediction_maker(rf,x_test)
  y_train_pred = prediction_maker_on_training(rf,x_train)
  r2(y_test,y_train,y_pred,y_train_pred)
  MAE(y_test,y_train,y_pred,y_train_pred)
  predVSactual(y_test,y_pred)
  overall , advice, color  = overall_monthly_volatility(y_pred)
  print(f"According to the big data frame , the volatility is {overall} and the advice is {advice}")


if __name__ == "__main__":
  main()
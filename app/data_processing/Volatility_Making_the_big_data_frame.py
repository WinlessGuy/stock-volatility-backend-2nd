import yfinance as yf
import pandas as pd

def ticker_name_retriever(number): # Number is used when the Top Stocks will be called in pipeline
  import pandas as pd
  if number == 1:
    tickers = [
  "NVDA","AAPL","MSFT","GOOG","GOOGL","AMZN","AVGO","META","TSLA","BRK-B",
  "NFLX","JNJ","ABBV","PLTR","COST","AMD","BAC","HD","PG","GE",
  "CVX","KO","CSCO",  "UNH","IBM","MU","WFC","MS","CAT","GS",
  "AXP","PM","TMUS","RTX","MRK","CRM","ABT","MCD","TMO","ISRG",
  "LIN","PEP","DIS","LRCX","UBER","APP","QCOM","T","INTU","AMGN",
  "C","AMAT","NOW","NEE","BLK","VZ","BX","INTC","SCHW","APH",
  "ANET","BKNG","TJX","DHR","BSX","GILD","ACN","KLAC","SPGI","HUM",
  "BA","TXN","PFE",  "SYK","ADBE","PANW","COF","ETN","CRWD","UNP",
  "WELL","PGR","LOW","DE","HON","MDT","PLD","ADI","CB","COP",
  "VRTX","HOOD","HCA"]
    return tickers
    
  tickers = [
  "NVDA","AAPL","MSFT","GOOG","GOOGL","AMZN","AVGO","META","TSLA","BRK-B",
  "LLY","JPM","WMT","V","ORCL","XOM","MA","NFLX","JNJ","ABBV",
  "PLTR","COST","AMD","BAC","HD","PG","GE","CVX","KO","CSCO",
  "UNH","IBM","MU","WFC","MS","CAT","GS","AXP","PM","TMUS",
  "RTX","MRK","CRM","ABT","MCD","TMO","ISRG","LIN","PEP","DIS",
  "LRCX","UBER","APP","QCOM","T","INTU","AMGN","C","AMAT","NOW",
  "NEE","BLK","VZ","BX","INTC","SCHW","APH","ANET","BKNG","TJX",
  "DHR","BSX","GILD","ACN","KLAC","SPGI","HUM","BA","TXN","PFE",
  "SYK","ADBE","PANW","COF","ETN","CRWD","UNP","WELL","PGR","LOW",
  "DE","HON","MDT","PLD","ADI","CB","COP","VRTX","HOOD","HCA",
  "KKR","PH","LMT","CEG","MCK","ADP","CME","CMCSA","CVS","SO",
  "BMY","SBUX","NEM","NKE","MO","DUK","GD","TT","MMM","MMC",
  "DELL","MCO","ICE","CDNS","AMT","DASH","SHW","ORLY","WM","UPS",
  "HWM","NOC","JCI","BK","EQIX","MAR","COIN","CTAS","AON","APO",
  "TDG","ECL","USB","MDLZ","ABNB","SNPS","ELV","WMB","CI","EMR",
  "PNC","REGN","ITW","BRO","GLW","RCL","TEL","MNST","SPG","GM",
  "AJG","DDOG","CSX","AEP","CMI","TRV","MSI","RSG","PWR","NSC",
  "AZO","CL","ADSK","FDX","HLT","PYPL","AFL","FTNT","SRE","KMI",
  "WDAY","EOG","AIZ", "AKAM", "ALB", "ALGN", "ALLE", "AOS", "APA", "APTV", "ARE", "AVB", "AVY",
    "AWK", "BALL", "BBY", "BEN", "BF.B", "BG", "BIIB", "BLDR", "BXP",
    "CAG", "CBOE", "CINF", "CNC", "CNP", "COO", "CPT", "CPAY", "CPB",
    "CRL", "CTRA", "D", "DAY", "DECK", "DG", "DGX", "DOC", "DOV", "DOW",
    "DRI", "DVN", "DXCM", "ECL", "EFX", "EG", "EIX", "EME", "ENPH", "EPAM",
    "ERIE", "ES", "ESS", "EVRG", "EXE", "EXPD", "FDS", "FE", "FFIV",
    "FRT", "FSLR", "FTV", "GEN", "GIS", "GL", "GNTX", "GPC", "GPN",
    "HAS", "HBAN", "HII", "HOLX", "HPE", "HRL", "HSIC", "HUBB",
    "IBKR", "IEX", "IFF", "ILMN", "INCY", "INVH", "IP", "IPG", "IRM",
    "IVZ", "JBL", "JBHT", "JKHY", "J", "KIM", "KEY",
    "LDOS", "LH", "LII", "LNT", "LULU", "LUV", "LYB",
    "MAA", "MAS", "MCHP", "MKC", "MHK", "MOS", "MOH", "MTB", "MTCH",
    "NCLH", "NDSN", "NI", "NTRS", "NVR", "NWS", "NWSA",
    "ODFL", "OMC", "ON", "PFG", "PHM", "PKG", "PNR", "PNW", "POOL",
    "PPL", "PSKY", "PTC", "Q", "REG", "RL", "ROL", "RVTY",
    "SBAC", "SJM", "SNA", "SOLS", "STLD", "STZ", "SW", "SWK", "SWKS", "SYF",
    "TAP", "TDY", "TECH", "TER", "TPR", "TRMB", "TSCO", "TSN", "TXT", "TYL",
    "UDR", "UHS", "ULTA", "VRSN", "VTRS", "VLTO",
    "WAT", "WST", "WY", "WYNN",
    "ZBH", "ZBRA"
  ]
  return tickers


def downloader(tck,number):
  import yfinance as yf
  downloads = []
  if number == 1:
    for i in range(len(tck)):
      df = pd.DataFrame(yf.download(tck[i] , start = '2025-01-01', end = '2025-12-31'))
      downloads.append(df)
    return downloads    


  for i in range(len(tck)):
    df = pd.DataFrame(yf.download(tck[i] , start = '2019-11-01', end = '2025-1-01'))
    downloads.append(df)
  return downloads


# Local Cleaning
# Flattening the things first

def flatten_The_tickers(tck):
  flat_dfs = []
  for df in tck:
    name = df.columns.get_level_values(1).unique()[0]
    df_copy = df.copy()
    df_copy.columns = df_copy.columns.droplevel(1)
    df_copy = df_copy.reset_index()
    df_copy["Ticker_Name"] = name
    # I dont want the date to be the index by default
    flat_dfs.append(df_copy)
  return flat_dfs


def NullsAndDups(tcks):
  cleaned_tcks = []
  for df in tcks:

    # Nulls
    if df.isnull().sum().any():
      nulls = df.isnull().sum()
      print(df["Ticker_Name"].iloc[0] , "nulls -> " , df.isnull().sum())
      df = df.dropna()
      print(df["Ticker_Name"].iloc[0] , "nulls -> " , df.isnull().sum())


    # Duplicates
    if df.duplicated().sum() > 0:
      dups = df.duplicated().sum()
      print(df["Ticker_Name"].iloc[0] , "dups ->" , df.duplicated().sum())
      df = df.drop_duplicates(keep = 'first')
      print(df["Ticker_Name"].iloc[0] , "dups ->" , df.duplicated().sum())
    cleaned_tcks.append(df)
  return cleaned_tcks

# Sorting the things according to dates
def sort_Date_N_Name(cleaned_tcks):
  for df in cleaned_tcks:
    df.sort_values("Date", inplace = True)
  return cleaned_tcks



#Local Feature Engineering
#Returns
def returns_calculation(dfs,number = 0):
  if number == 1:
    dfs["Returns"] = dfs["Close"].pct_change()
    return dfs
  for df in dfs:
    df["Returns"] = df["Close"].pct_change()
  return dfs


#Rolling Volatility
# We use the rolling window of 20 days
# The first N days will be null
def rolling_vol(dfs,number = 0):
  if number == 1:
    dfs["Rolling Volatility"] = dfs["Returns"].rolling(window = 20).std()
    return dfs
  for df in dfs:
    df["Rolling Volatility"] = df["Returns"].rolling(window = 20).std()
  return dfs


#Moving AVG
# Moving AVG tells about the general direction of the stock
def EMA_calculator(dfs, number = 0):
  if number == 1:
    dfs["EMA"] = dfs["Close"].ewm(span = 20, adjust = False).mean() 
    return dfs
  for df in dfs:
    df["EMA"] = df["Close"].ewm(span = 20, adjust = False).mean()
  return dfs


#Momentum
def momentum_Calculator(dfs,number = 0):
  if number == 1:
    dfs["Momentum"] = dfs["Close"] - dfs["Close"].shift(20) 
    return dfs
  for df in dfs:
    df['Momentum'] = df["Close"] - df["Close"].shift(20)
  return dfs


#Volume Ratio
def volume_ratio_calculator(dfs,number = 0):
  if number == 1:
    dfs["Volume Ratio"] = dfs["Volume"] / dfs["Volume"].rolling(window = 20).mean()
    return dfs
  for df in dfs:
    df["Volume Ratio"] = df["Volume"] / df["Volume"].rolling(window = 20).mean()
  return dfs


#Lagged Volatility
def lagged_volatility_calculator(dfs,number = 0):
  if number == 1:
    dfs["Lagged Volatility"] = dfs["Rolling Volatility"].shift(20)
    return dfs
  for df in dfs:
    df["Lagged Volatility"] = df["Rolling Volatility"].shift(20)
  return dfs

#Future Volatility
def future_volatility_calculator(dfs, number = 0):
  if number == 1:
    dfs["Future Volatility"] = dfs["Rolling Volatility"].shift(-20)
    return dfs
  for df in dfs:
    df["Future Volatility"] = df["Rolling Volatility"].shift(-20)
  return dfs


def feature_checking(dfs):
  for i in range(len(dfs)):
    print(i , " -> " , dfs[i].columns)




#Making the big Data Frame
def big_DF_Creator(cleaned_tcks):
  DF = pd.concat(cleaned_tcks , axis = 0)
  DF.drop(columns = ["Adj Close"], inplace = True)
  #print(DF.head(5))
  return DF


#Sorting according to names and dates
def sort_Name_N_Date(DF):
  DF.sort_values(["Ticker_Name" , "Date"] , inplace = True)
  DF.reset_index(drop = True)
  return DF



# Checking the null values
def Null_cleaner(DF):
  for i in DF.columns:
    print(i , " nulls ->" , DF[i].isnull().sum())
    #print(i , " dups ->" , DF[i].duplicated().sum())
  # Clean them nulls
  DF = DF.dropna(subset = ['Future Volatility'])
  DF = DF.ffill()
  DF = DF.bfill()
  for i in DF.columns:
    print(i , " nulls ->" , DF[i].isnull().sum())
    #print(i , " dups ->" , DF[i].duplicated().sum())
  return DF



# Outlier detection and handling
from pandas.core.dtypes.common import is_numeric_dtype
import matplotlib.pyplot as plt
import seaborn as sns

def outlier_Detector(df, inp):
  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      if inp == 1:
        sns.boxplot(x = df[i])
        plt.title(i)
        plt.show()

      Q1 = df[i].quantile(0.25)
      Q3 = df[i].quantile(0.75)
      IQR = Q3 - Q1
      lower_bound = Q1 - (1.5 * IQR)
      upper_bound = Q3 + (1.5 * IQR)
      outliers = len(df[(df[i] < lower_bound) | (df[i] > upper_bound)])
      print(f"The outliers in {i} are {(outliers)}")
    else:
      continue

# Handling the outliers
def outlier_handler(df):
  from scipy.stats.mstats import winsorize
  import pandas as pd

  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      df[i] = pd.Series(winsorize(df[i] , limits = (0.10,0.10)))
    else:
      continue
  return df


# Log transformation on Volume

def fix_volume(DF):
  import numpy as np
  from scipy.stats.mstats import winsorize
  DF["Volume"] = np.log1p(DF["Volume"])
  DF["Volume"] = pd.Series(winsorize(DF["Volume"] , limits = (0.10,0.10)))
  return DF



# Detecting skewness
def histogram_plotter(df):
  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      plt.hist(df[i] , bins = 50 , edgecolor = "Black")
      #plt.grid(True)
      plt.title(i)
      plt.show()

#histogram_plotter(DF)
def skewness_Detector(df):
  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      skew_value = df[i].skew()
      print(f"Skew of {i} -> {skew_value}")
    else:
      continue



# Handling skewness
from scipy.stats import yeojohnson

def skewness_handler(df):
  from scipy.stats import yeojohnson # Importing again because it might not be imported when running the pipeline
  import pandas as pd
  for i in df.columns:
    if pd.api.types.is_numeric_dtype(df[i]):
      if df[i].nunique() <=1:
        continue
      df[i], lmbda = yeojohnson(df[i])
  return df



# Use transformation on Volume if it makes more noise
#log transformation on Volume
def log_transformer(DF):
  import numpy as np
  DF["Volume"] = np.log1p(DF["Volume"])
  return DF



# The main function
def main():
  tickers = ticker_name_retriever(0)
  #print(len(tickers))
  #downloaded_tck = []
  downloaded_tck = downloader(tickers,0)
  import copy
  testing_tck = copy.deepcopy(downloaded_tck) #Making the copy of the original data frames
  flat_tck = flatten_The_tickers(testing_tck)
  print(f"The data frames are flat now, printing them\n")
  print(flat_tck[0].head(10))
  #Nulls and dups
  cleaned_tcks = NullsAndDups(flat_tck_copy)
  #Sorting according to the dates
  cleaned_tcks = sort_Date_N_Name(cleaned_tcks)
  #copy_cleaned_tcks = copy.deepcopy(cleaned_tcks)
  #copy_cleaned_tcks = returns_calculation(copy_cleaned_tcks)
  cleaned_tcks = returns_calculation(cleaned_tcks)
  #print(f"The Returns feature has been added to the data frames")
  #print(cleaned_tcks[1].head(5))

  # rv mtlb rolling volatility tickers
  rv_tcks = copy.deepcopy(cleaned_tcks)
  rv_tcks = rolling_vol(rv_tcks)
  cleaned_tcks = rv_tcks
  #print(f"The rolling volatility has been added , checking the features now")
  #print(cleaned_tcks[0].head(1))

  copy_for_EMA = copy.deepcopy(cleaned_tcks)
  copy_for_EMA = EMA_calculator(copy_for_EMA)
  cleaned_tcks = copy_for_EMA
  #print(f"Moving AVG has been added")
  #print(cleaned_tcks[0].head(1))

  # Making the copy again mate
  copy_for_momentum = copy.deepcopy(cleaned_tcks)
  copy_for_momentum = momentum_Calculator(copy_for_momentum)
  #print(copy_for_momentum[0])
  cleaned_tcks = copy_for_momentum
  #print(f"Momentum has been added")
  #print(cleaned_tcks[0].head(1))


  copy_for_vol_r = copy.deepcopy(cleaned_tcks)
  volume_ratio_calculator(copy_for_vol_r)
  #print(copy_for_vol_r[0].head(22))
  cleaned_tcks = copy_for_vol_r
  #print(f"Volume Ratio has been added")
  #print(cleaned_tcks[0].head(2))



  copy_for_lagged_volatility = copy.deepcopy(cleaned_tcks)
  copy_for_lagged_volatility = lagged_volatility_calculator(copy_for_lagged_volatility)
  cleaned_tcks = copy_for_lagged_volatility
  #print(f"Lagged volatility has been added")
  #print(cleaned_tcks[0].head(2))

  copy_for_future_vol = copy.deepcopy(cleaned_tcks)
  copy_for_future_vol = future_volatility_calculator(copy_for_future_vol)
  #print(copy_for_future_vol[0].tail(40))
  cleaned_tcks = copy_for_future_vol
  #print(f"Future Volatility has been added")
  #print(cleaned_tcks[0].tail(25))


  feature_checking(cleaned_tcks)
  DF = big_DF_Creator(cleaned_tcks)
  print(f"The shape of the big Data Frame")
  print(DF.shape)

  DF = sort_Name_N_Date(DF)
  DF = Null_cleaner(DF)
  print(f"The nulls in the data frame after the null cleaning")

  outlier_Detector(DF,0)
  DF = outlier_handler(DF)
  print(f"Outliers after being handelled properly")
  outlier_Detector(DF,0)

  DF = fix_volume(DF)
  outlier_Detector(DF,0)
  skewness_Detector(DF)
  DF = skewness_handler(DF)

  #DF = log_transformer(DF)
  print(f"Skewness has been handelled now")
  skewness_Detector(DF)

  #Downloading the big Data Frame now
  DF.to_csv("C:\\Users\\acer\\Desktop\\Proj X 22\\Extra\\FinalDataFrame.csv",index = False)

if __name__ == "__main__":
  main()
#please use google collab
# Import libraries

import pandas as pd
import plotly.express as px
import datetime 
import requests
import json

# Reading and understanding our data
# 
# The dataset in this lab is Monthly average retail prices for gasoline and fuel oil, by geography .
gasoline = pd.read_csv("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-ML0232EN-SkillsNetwork/asset/18100001.csv")
gasoline.head()
# 
# Let's find out how many entries there are in our dataset, using shape function.

gasoline.shape
# Using info function, we will take a look at our types of data.

gasoline.info()
# Using columns method, we will print all the column names.

gasoline.columns

# Below, we will check for any missing values.

gasoline.isnull().sum()

#Data Wrangling
#Selecting and renaming the columns of interest

data = (gasoline[['REF_DATE','GEO','Type of fuel','VALUE']]).rename(columns={"REF_DATE" : "DATE", "Type of fuel" : "TYPE"})
data.head()
# Splitting the columns


data[['City', 'Province']] = data['GEO'].str.split(',', n=1, expand=True)
data.head()
# Changing to datetime format



data['DATE'] = pd.to_datetime(data['DATE'], format='%b-%y')
data['Month'] = data['DATE'].dt.month_name().str.slice(stop=3)
data['Year'] = data['DATE'].dt.year
data.head()
#The describe() function provides statistical information about the numeric variables. Since we only have the 'VALUE' variable that we want statistical information on, we will filter it by data.VALUE.describe() function.

data.VALUE.describe()
# can also use  data['VALUE'].describe()
#Now, it is useful to know what is inside our categorical variables. We will use unique().tolist() functions to print out all of our 'GEO' colunm.

data.GEO.unique().tolist()
# can also use  data['GEO'].unique().tolist()
data.GEO.unique().tolist()
# can also use  data['GEO'].unique().tolist()


#1 print out all categories in 'TYPE' column.

data.TYPE.unique().tolist()

#Data Filtering
# This section will introduce you to some of the most common filtering techniques when working with pandas dataframes.

#select the data that shows the price of the 'household heating fuel', in Vancouver, in 1990.
#2a
start= data[( data['Year'] ==  1990) & (data['TYPE'] == "Household heating fuel") & (data['City']=='Vancouver')]
start

#2b select the data that shows the price of the 'household heating fuel', in Vancouver, in the years of 1979 and 2021.
start2= data[( data['Year'] <=  1979) | ( data['Year'] ==  2021) & (data['TYPE'] == "Household heating fuel") & (data['City']=='Vancouver')]
start2

exercise3a = data.groupby(['Month'])['VALUE'].max()
exercise3b = data.groupby(['Year', 'City'])['VALUE'].median()


#Visualizing the data with pandas plotly.express
#4
type_gas = data.groupby(['Year', 'TYPE'])['VALUE'].mean().reset_index(name ='Type').round(2)
fig = px.line(type_gas,
                   x='Year', y = "Type", 
                   color = "TYPE", color_discrete_sequence=px.colors.qualitative.Light24)
fig.update_traces(mode='markers+lines')
fig.update_layout(
    title="Fuel Type Price Trend",
    xaxis_title="Year",
    yaxis_title="Annual Average Price, Cents per Litre")
fig.show()

px.colors.diverging.Tropic
px.colors.diverging.Temps
px.colors.sequential.Greens
px.colors.sequential.Reds


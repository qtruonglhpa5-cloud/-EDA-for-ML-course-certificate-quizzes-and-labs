#We will be using the iris data set for this.
#This is a data set with iris species and sepal and petal measurements.
#The data is in a file called iris_data.csv.
#Please use collab


# Install required libraries (Colab usually has these already, but just in case)
!pip install numpy pandas seaborn matplotlib

import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset directly from URL
path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-ML0232EN-SkillsNetwork/asset/iris_data.csv"
data = pd.read_csv(path)

# Preview dataset
print("First 5 rows:")
print(data.head(), "\n")

# Number of rows
print("Number of rows:", data.shape[0])

# Column names
print("Column names:", data.columns.tolist())

# Data types
print("\nData types:")
print(data.dtypes)



#Q2 Examine the species names and note that they all begin with 'Iris-'.
# Remove this portion of the name so the species name is shorter.

### BEGIN SOLUTION
# The str method maps the following function to each entry as a string
data['species'] = data.species.str.replace('Iris-', '')
# alternatively
# data['species'] = data.species.apply(lambda r: r.replace('Iris-', ''))

data.head()
### END SOLUTION

#Q3 Determine the following:

#The number of each species present. (Hint: check out the series .value_counts method.)
#The mean, median, and quantiles and ranges (max-min) for each petal and sepal measurement.
### BEGIN SOLUTION
# One way to count each species
data.species.value_counts()

# Select just the rows desired from the 'describe' method and add in the 'median'
stats_df = data.describe()
stats_df = data.describe()
stats_df.loc['range'] = stats_df.loc['max'] - stats_df.loc['min']

out_fields = ['mean','25%','50%','75%', 'range']
stats_df = stats_df.loc[out_fields]
stats_df.rename({'50%': 'median'}, inplace=True)
stats_df
### END SOLUTION

#Q4
# Calculate the following for each species in a separate dataframe:
# 
# The mean of each measurement (sepal_length, sepal_width, petal_length, and petal_width).
# The median of each of these measurements.

### BEGIN SOLUTION
# The mean calculation
data.groupby('species').mean()
# The median calculation
data.groupby('species').median()
# applying multiple functions at once - 2 methods

data.groupby('species').agg(['mean', 'median'])  # passing a list of recognized strings
data.groupby('species').agg([np.mean, np.median])  # passing a list of explicit aggregation functions

# If certain fields need to be aggregated differently, we can do:
from pprint import pprint

agg_dict = {field: ['mean', 'median'] for field in data.columns if field != 'species'}
agg_dict['petal_length'] = 'max'
pprint(agg_dict)
data.groupby('species').agg(agg_dict)
### END SOLUTION

# Q5
# Make a scatter plot of sepal_length vs sepal_width using Matplotlib. Label the axes and give the plot a title.


### BEGIN SOLUTION
import matplotlib.pyplot as plt
%matplotlib inline
# A simple scatter plot with Matplotlib
ax = plt.axes()

ax.scatter(data.sepal_length, data.sepal_width)

# Label the axes
ax.set(xlabel='Sepal Length (cm)',
       ylabel='Sepal Width (cm)',
       title='Sepal Length vs Width');
### END SOLUTION

# Q6
# Make a histogram of any one of the four features. Label axes and title it as appropriate.
### BEGIN SOLUTION
# Using Matplotlib's plotting functionality
ax = plt.axes()
ax.hist(data.petal_length, bins=25);

ax.set(xlabel='Petal Length (cm)', 
       ylabel='Frequency',
       title='Distribution of Petal Lengths');
# Alternatively using Pandas plotting functionality
ax = data.petal_length.plot.hist(bins=25)

ax.set(xlabel='Petal Length (cm)', 
       ylabel='Frequency',
       title='Distribution of Petal Lengths');
### END SOLUTION

# Q7
# create a single plot with histograms for each feature (petal_width, petal_length, sepal_width, sepal_length) overlayed.

import seaborn as sns
sns.set_context('notebook')
### BEGIN SOLUTION
features = ['sepal_length','sepal_width','petal_length','petal_width']
axes = data[features].hist(bins=25, figsize=(10,8))

for ax in axes.flatten():
    ax.set_xlabel('Size (cm)')
    ax.set_ylabel('Frequency')

plt.suptitle("Histograms of Iris Features")
plt.tight_layout()
### END SOLUTION
        

# Q8
# Using Pandas, make a boxplot of each petal and sepal measurement.
### BEGIN SOLUTION
# Here we have four separate plots
data.boxplot(by='species');
### END SOLUTION

# Q9
# make a single boxplot where the features are separated in the x-axis and species are colored with different hues.

### BEGIN SOLUTION
# First we have to reshape the data so there is 
# only a single measurement in each column

plot_data = (data
             .set_index('species')
             .stack()
             .to_frame()
             .reset_index()
             .rename(columns={0:'size', 'level_1':'measurement'})
            )

plot_data.head()
### END SOLUTION

### BEGIN SOLUTION
# Now plot the dataframe from above using Seaborn

sns.set_style('white')
sns.set_context('notebook')
sns.set_palette('dark')

f = plt.figure(figsize=(6,4))
sns.boxplot(x='measurement', y='size', 
            hue='species', data=plot_data);
### END SOLUTION

# Q10
# Make a pairplot with Seaborn to examine the correlation between each of the measurements.

### BEGIN SOLUTION
sns.set_context('talk')
sns.pairplot(data, hue='species');
### END SOLUTION
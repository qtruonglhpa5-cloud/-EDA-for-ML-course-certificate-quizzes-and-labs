#Please use google colab
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
%matplotlib inline
import seaborn as sns

import scipy.stats as stats 
from scipy.stats import chi2_contingency

from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

#Let's read the data into pandas data frame and look at the first 5 rows using the head() method.

URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-ML0232EN-SkillsNetwork/asset/insurance.csv'
data = pd.read_csv(URL)


data.head()
#By using info function, we will take a look at our types of data.

data.info()
#The describe() function provides the statistical information about the numeric variables.
data.describe()

smoker_char = data[data['smoker'] == 'yes']['charges']
nonsmoker_char = data[data['smoker'] == 'no']['charges']

female_children = data[data['sex'] == 'female']

# Q1
# Calculate population mean of the nonsmokers.
nsch_mean = nonsmoker_char.mean()
nsch_mean

#plot our smoking versus nonsmoking populations by using seaborn boxplot() function.

sns.boxplot(x=data.charges,y=data.smoker,data=data).set(title="Fig:1 Smoker vs Charges")
# Calculate t-value and p-value of charges for smoking and nonsmoking populations.

alpha=0.05
t_val2, p_value2 = stats.ttest_ind(smoker_char, nonsmoker_char)
p_value_onetail=p_value2/2
print("t_value = {} , p_value ={} , p_value_onetail = {}".format(t_val2, p_value2, p_value_onetail))
#chi-square statistic: 7.343477761407071 , p_value: 0.06171954839170541 , degree of freedom: 3 ,expected frequencies: [[257.65022422  66.34977578]

# Q2
# Use print() function to state your conclusions based on the calculated statistics. What are the conclusions?
if p_value2:
    print("Conclusion:Since p value {} is greater than alpha {} ". format (p_value_onetail,alpha))
else:
    print("Failed to reject null hypothesis that average charges for smokers are less than nonsmoker.")
#Q3
# draw the boxplots to visualize the difference in bmi values between these 3 groups.
sns.boxplot(x="children", y="bmi", data=female_children)
plt.grid()
plt.show()


# q4
# print your conclusion statements whether to reject or accept the null hypothesis. What are your conclusions about the hypothesis?


contingency= pd.crosstab(data.region, data.smoker)
contingency

contingency.plot(kind='bar')

chi2, p_val, dof, exp_freq = chi2_contingency(contingency, correction = False)
print('chi-square statistic: {} , p_value: {} , degree of freedom: {} ,expected frequencies: {} '.format(chi2, p_val, dof, exp_freq))

    
if (p_val < 0.05):
    print('Reject the null hypothesis, that the smokers proportions are not significantly different across the different regions')
else:
    print('Accept the null hypothesis, that the smokers proportions are not significantly different across the different regions')
    
# Conclusion: We failed to reject that the proportions of smokers are not significantly different across different regions. Therefore, the proportions of smokers are different across different regions.

#Please use google collab

# Hypothesis Testing
%pylab inline

%config InlineBackend.figure_formats = ['svg']

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats 
import math

#Find the number of coin flips a person would need to guess correctly for us to believe they're clairvoyant.
from scipy.stats import binom
print(binom.ppf(0.95,100,0.5)+1)


#Hypothesis A: There is no predictive power * Hypothesis B: There is a 60% predictive power

#Each is a normal curve, with one centered at 50% and the other at 60%.
mu = 50
variance = 10
sigma = math.sqrt(variance)
x = np.linspace(1, 100, 200)
plt.plot(x,stats.norm.pdf(x, mu, sigma))
​
mu = 60
variance = 10
sigma = math.sqrt(variance)
x = np.linspace(1, 100, 200)
plt.plot(x,stats.norm.pdf(x, mu, sigma))
​
plt.xlim(30,80)
plt.show()
#And 57 correct guesses falls within the 95% confidence of both the curves:

print (1 - binom.cdf(57, 100, 0.5))
print (binom.cdf(57, 100, 0.6))


# 1 Decrease confidence
# Since we have a claim at 50 and 60, we can pick the mid-point, which is 55. We can say if I can predict over 55, then I have predictive power. This would mean that we have decreased our confidence level.
# 
print (1 - binom.cdf(55, 100, 0.5))
print (binom.cdf(54, 100, 0.6))
# ** At an 87% percent confidence level, we can say that I have some predictive power, since I got 57 tosses correct.**
# 
# Not ideal; we picked a number, which is prone to bias, rather than a confidence interval.
# 
# 2 Be biased
# But it is not neccessary that we bias the two hypotheses equally and pick the midpoint the way we did. The cut-off point can be anywhere. Currently, our error margins are even. The chance that someone has predictive power and we say no is 13% and the chance that someone has no power and we say they do is also 13%. As we change the cutoff, one error goes down and the other goes way up.
# 
# For example, if we stuck with the original 95% on a coin being fair:
# 
binom.ppf(0.95, 100, 0.5)
#this is the inverse of the cdf functions above
# Then our cutff is 58. Our two errors will be:

print (1-binom.cdf(58, 100, 0.5))
print (binom.cdf(58, 100, 0.6))


#3 Increase sample size
#The best scenario though is to increase the sample size.
#Imagine what happens we did 1000 tosses instead of 100.

mu = 50
variance = 1
sigma = math.sqrt(variance)
x = np.linspace(1, 100, 1000)
plt.plot(x,stats.norm.pdf(x, mu, sigma))
​
mu = 60
variance = 1
sigma = math.sqrt(variance)
x = np.linspace(1, 100, 1000)
plt.plot(x,stats.norm.pdf(x, mu, sigma))
​
plt.xlim(45,65)
plt.show()
The two normal curves are completely seperated now.

print (binom.ppf(0.95,1000,0.5))
print (binom.ppf(0.05,1000,0.6))

#What are our errors now?

print (1-binom.cdf(550, 1000, 0.5))
print (binom.cdf(550, 1000, 0.6))
#With a cutoff of 550, both our errors come down to under 0.1%.
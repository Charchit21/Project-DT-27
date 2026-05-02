from scipy.stats import poisson

mu = 10

prob_12_or_more = 1 - poisson.cdf(11, mu)

prob_between_12_18 = poisson.cdf(18, mu) - poisson.cdf(11, mu)

print(f"Probability of 12 or more rainy days: {prob_12_or_more:.4f}")
print(f"Probability of between 12 and 18 rainy days: {prob_between_12_18:.4f}")
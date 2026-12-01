# TASK 1
# a)(i)

# 10, 100, 1000, 10000. (8 marks).
# binomial10 <- rbinom(10, size = 4, prob = 0.5)
# plot(hist(binomial10, breaks = 4 + 0.5))
# binomial100 <- rbinom(100, size = 4, prob = 0.5)
# plot(hist(binomial100, breaks = 4 + 0.5))
# binomial1000 <- rbinom(1000, size = 4, prob = 0.5)
# plot(hist(binomial1000, breaks = 4 + 0.5))
# binomial10000 <- rbinom(10000, size = 4, prob = 0.5)
# plot(hist(binomial10000, breaks = 4 + 0.5))


# (a)(ii)
# 10, 100, 1000, 10000. (8 marks)

# poisson10 <- rpois(10, 1)
# plot(hist(poisson10, breaks = 8 + 0.5))
# poisson100 <- rpois(100, 1)
# plot(hist(poisson100, breaks = 8 + 0.5))
# poisson1000 <- rpois(1000, 1)
# plot(hist(poisson1000, breaks = 8 + 0.5))
# poisson10000 <- rpois(10000, 1)
# plot(hist(poisson10000, breaks = 8 + 0.5))

# TASK 2 

#a)
# n <- 1000
# samples <- rbinom(1000, 4, 0.5)
# partmeans <- cumsum(samples) / (1:1000)
# plot(partmeans, type = "l", ylim = c(1, 3), col="purple",
# xlab="sample size", ylab="mean",
# main="Convergence of sample means to expectation")
# samples <- rbinom(n, 4, 0.5)
# partmeans <- cumsum(samples) / (1:n)
# points(partmeans, type = "l", col = "purple")

# abline(h = 2)


# TASK 3
# The Central Limit Theorem (CLT) states that, for a sufficiently large sample size, the distribution of the
# sample mean will be approximately normally distributed, regardless of the original distribution of the
# data.
# Your task is to:
# • Simulate random samples from the Poisson distribution (same parameters as above).
# • Repeat 1000 times: simulate a random sample of size 100 and compute the sample mean. Create
# a vector storing each of these 1000 sample means. Hint: you might find the replicate command
# useful here.
# • Plot a histogram of the sample means (you should make a density plot).
# • Identify the theoretical normal distribution which the CLT tells us approximates the distribution
# of the sample mean.
# • Compare the histogram of the sample means to the PDF of the theoretical normal distribution.
# Required output:


# (a) Provide a density histogram of the sample means, together with a plot of the PDF of the theoretical
# normal distribution on the same axes. (8 marks)

lambda <- 5            
n <- 100                   

sample_means <- replicate(1000, mean(rpois(n, lambda = lambda)))

clt_mean <- lambda
clt_sd <- sqrt(lambda / n)

hist(sample_means,freq = FALSE, breaks = 25, col = "purple")

curve(dnorm(x, mean = clt_mean, sd = clt_sd),
      col = "cyan",
      lwd = 2,
      add = TRUE)

# TASK 1
# a)(i)

# 10, 100, 1000, 10000. (8 marks).
set.seed(123)
# binomial10 <- rbinom(10, size = 4, prob = 0.5)
# print(mean(binomial10))
# print(var(binomial10))
# plot(hist(binomial10, breaks = 4 + 0.5))
# binomial100 <- rbinom(100, size = 4, prob = 0.5)
# print(mean(binomial100))
# print(var(binomial100))
# plot(hist(binomial100, breaks = 4 + 0.5))
# binomial1000 <- rbinom(1000, size = 4, prob = 0.5)
# print(mean(binomial1000))
# print(var(binomial1000))
# plot(hist(binomial1000, breaks = 4 + 0.5))
# binomial10000 <- rbinom(10000, size = 4, prob = 0.5)
# plot(hist(binomial10000, breaks = 4 + 0.5))
# print(mean(binomial10000))
# print(var(binomial10000))


# (a)(ii)
# 10, 100, 1000, 10000. (8 marks)

# poisson10 <- rpois(10, 1)
# print(mean(poisson10))
# print(var(poisson10))
# plot(hist(poisson10, breaks = 8 + 0.5))
# poisson100 <- rpois(100, 1)
# print(mean(poisson100))
# print(var(poisson100))
# # plot(hist(poisson100, breaks = 8 + 0.5))
# poisson1000 <- rpois(1000, 1)
# print(mean(poisson1000))
# print(var(poisson1000))
# # plot(hist(poisson1000, breaks = 8 + 0.5))
# poisson10000 <- rpois(10000, 1)
# print(mean(poisson10000))
# print(var(poisson10000))
# # plot(hist(poisson10000, breaks = 8 + 0.5))

# TASK 2 

#a)

# samples <- rbinom(1000, 4, 0.5)
# partmeans <- cumsum(samples) / (1:1000)
# plot(partmeans, type = "l", ylim = c(1, 3), col="purple",
# xlab="sample size", ylab="mean",
# main="Convergence of sample means to expectation")
# samples <- rbinom(1000, 4, 0.5)
# partmeans <- cumsum(samples) / (1:1000)
# points(partmeans, type = "l", col = "purple")

# abline(h = 2)
# samplemean = mean(binom1000)
# plot(samplemean)

lambda <- 5
n <- 100
reps <- 1000

sample_means <- replicate(1000, mean(rpois(n, lambda = lambda)))

clt_mean <- lambda
clt_sd <- sqrt(lambda / n)

hist(sample_means, freq = FALSE, breaks = 25, col = "lightblue")

curve(dnorm(x, mean = clt_mean, sd = clt_sd),  col = "red",  lwd = 2,  add = TRUE)

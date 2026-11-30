# a)(i) Provide four histograms for the Bin(4, 0.5) distribution corresponding to each of the sample sizes

# 10, 100, 1000, 10000. (8 marks).
# binomial10 = rbinom(10, size = 4, prob = 0.5)
# plot(hist(binomial10, breaks = 4 + 0.5))
# binomial100 = rbinom(100, size = 4, prob = 0.5)
# plot(hist(binomial100, breaks = 4 + 0.5))
# binomial1000 = rbinom(1000, size = 4, prob = 0.5)
# plot(hist(binomial1000, breaks = 4 + 0.5))
# binomial10000 = rbinom(10000, size = 4, prob = 0.5)
# plot(hist(binomial10000, breaks = 4 + 0.5))


# (a)(ii) Provide four histograms for the Pois(1) distribution. corresponding to each of the sample sizes
# 10, 100, 1000, 10000. (8 marks)

# poisson10 = rpois(10, 1)
# plot(hist(poisson10, breaks = 8 + 0.5))
# poisson100 = rpois(100, 1)
# plot(hist(poisson100, breaks = 8 + 0.5))
# poisson1000 = rpois(1000, 1)
# plot(hist(poisson1000, breaks = 8 + 0.5))
# poisson10000 = rpois(10000, 1)
# plot(hist(poisson10000, breaks = 8 + 0.5))


# (b) Provide a table with a four rows and four columns containing the key summary statistics. The rows
# should be, respectively, the sample means for the Binomial, the sample variances for the Binomial, the
# sample means for the Poisson, the sample variances for the Poisson. The columns should be the four
# sample sizes 10, 100, 1000, 10000. You should clearly show the R code that you have used to evaluate
# the summary statistics, but you can typeset the table itself however you like. (8 marks)


# (c) Describe what you observe. Give maximum three bullet points. (6 marks)
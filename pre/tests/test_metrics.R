source("R/metrics.R")
source("R/data.R")
stopifnot(rmse(c(1, 2), c(1, 2)) == 0,
          isTRUE(all.equal(rmse(c(1, 2), c(2, 3)), 1)),
          mae(c(1, 3), c(2, 5)) == 1.5,
          jaccard(character(0), character(0)) == 1,
          jaccard("a", "b") == 0,
          isTRUE(all.equal(jaccard(c("a", "b"), c("b", "c")), 1/3)),
          jaccard(c("a", "a"), "a") == 1,
          identical(simulate_students(30, 42), simulate_students(30, 42)))
cat("Metric and data-generation checks passed.\n")

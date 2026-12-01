# Fictional educational data; no real student records are used.
simulate_students <- function(n, seed) {
  stopifnot(length(n) == 1L, n >= 20, n == as.integer(n))
  set.seed(seed)
  d <- data.frame(
    study_hours = runif(n, 1, 10),
    attendance = runif(n, 50, 100),
    previous_score = runif(n, 40, 100)
  )
  d$score <- with(d, 15 + 0.35 * previous_score +
    0.15 * attendance + 1.4 * study_hours +
    8 * (study_hours > 6 & attendance > 80) + rnorm(n, 0, 4))
  d
}

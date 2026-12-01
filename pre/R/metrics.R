rmse <- function(y, p) {
  stopifnot(length(y) == length(p), length(y) > 0L,
            all(is.finite(y)), all(is.finite(p)))
  sqrt(mean((y - p)^2))
}

mae <- function(y, p) {
  stopifnot(length(y) == length(p), length(y) > 0L,
            all(is.finite(y)), all(is.finite(p)))
  mean(abs(y - p))
}

jaccard <- function(a, b) {
  a <- unique(a)
  b <- unique(b)
  u <- union(a, b)
  if (length(u) == 0L) return(1)
  length(intersect(a, b)) / length(u)
}

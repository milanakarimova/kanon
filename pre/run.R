if (!requireNamespace("pre", quietly = TRUE)) {
  stop("Install package 'pre' before running this script.")
}
source("R/data.R")
source("R/metrics.R")
dir.create("results", showWarnings = FALSE)

train <- simulate_students(300, 101)
test <- simulate_students(200, 202)
seeds <- c(11, 22, 33, 44, 55)
baseline <- lm(score ~ ., data = train)
p <- predict(baseline, newdata = test)
scores <- data.frame(model = "linear", seed = NA_integer_,
                     RMSE = rmse(test$score, p), MAE = mae(test$score, p))
rules <- vector("list", length(seeds))

for (i in seq_along(seeds)) {
  set.seed(seeds[i])
  fit <- pre::pre(score ~ ., data = train)
  p <- as.numeric(predict(fit, newdata = test, type = "response"))
  scores <- rbind(scores, data.frame(model = "PRE", seed = seeds[i],
    RMSE = rmse(test$score, p), MAE = mae(test$score, p)))
  cf <- as.data.frame(coef(fit))
  stopifnot(all(c("coefficient", "description", "rule") %in% names(cf)))
  active <- cf[!is.na(cf$description) & cf$coefficient != 0 &
                 cf$rule != "(Intercept)", , drop = FALSE]
  rules[[i]] <- unique(as.character(active$description))
  write.csv(cf, sprintf("results/coefficients_%d.csv", seeds[i]), row.names = FALSE)
}

pairs <- combn(seq_along(seeds), 2)
agreement <- data.frame(seed_a = seeds[pairs[1, ]], seed_b = seeds[pairs[2, ]],
  jaccard = apply(pairs, 2, function(ix) jaccard(rules[[ix[1]]], rules[[ix[2]]])))
write.csv(scores, "results/test_metrics.csv", row.names = FALSE)
write.csv(agreement, "results/rule_agreement.csv", row.names = FALSE)
writeLines(capture.output(sessionInfo()), "results/session_info.txt")

png("results/pilot_summary.png", width = 1000, height = 450)
par(mfrow = c(1, 2), mar = c(5, 4, 3, 1))
plot(seeds, scores$RMSE[scores$model == "PRE"], pch = 19,
     xlab = "Fit seed", ylab = "Test RMSE", main = "Predictive error")
abline(h = scores$RMSE[scores$model == "linear"], lty = 2)
boxplot(agreement$jaccard, ylim = c(0, 1), ylab = "Jaccard similarity",
        main = "Exact rule agreement")
invisible(dev.off())
print(scores)
print(agreement)

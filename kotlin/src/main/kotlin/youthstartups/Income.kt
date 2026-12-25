package youthstartups

import kotlin.math.exp
import kotlin.math.ln
import kotlin.math.sqrt

/** Skewed incomes: the logarithm is normal with mean [mu] and standard deviation [sigma]. */
data class SkewedIncome(val mu: Double, val sigma: Double) {
    val median: Double get() = exp(mu)
    val mean: Double get() = exp(mu + sigma * sigma / 2)

    fun shareBelow(x: Double): Double = Normal.cdf((ln(x) - mu) / sigma)

    /** Share of all income that goes to the top fraction [q] of people. */
    fun topShare(q: Double): Double = Normal.cdf(sigma - Normal.quantile(1 - q))

    companion object {
        fun fromShares(x1: Double, below1: Double, x2: Double, below2: Double): SkewedIncome {
            require(0 < x1 && x1 < x2 && below1 < below2)
            val z1 = Normal.quantile(below1)
            val sigma = ln(x2 / x1) / (Normal.quantile(below2) - z1)
            return SkewedIncome(ln(x1) - sigma * z1, sigma)
        }

        fun fromMedianMean(median: Double, mean: Double): SkewedIncome {
            require(0 < median && median < mean)
            return SkewedIncome(ln(median), sqrt(2 * ln(mean / median)))
        }
    }
}

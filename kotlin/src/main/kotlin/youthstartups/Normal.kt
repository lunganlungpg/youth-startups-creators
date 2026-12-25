package youthstartups

import kotlin.math.PI
import kotlin.math.abs
import kotlin.math.exp
import kotlin.math.sqrt

/** The standard normal distribution, which Kotlin's library does not have. */
object Normal {
    fun density(x: Double): Double = exp(-x * x / 2) / sqrt(2 * PI)

    /** P(Z <= x). A series near zero, a continued fraction in the tails. */
    fun cdf(x: Double): Double {
        if (abs(x) > 3) {
            var fraction = 0.0
            for (k in 200 downTo 1) fraction = k / (abs(x) + fraction)
            val tail = density(x) / (abs(x) + fraction)
            return if (x > 0) 1 - tail else tail
        }
        var term = x
        var sum = x
        var k = 1
        while (abs(term) > 1e-17) {
            term *= x * x / (2 * k + 1)
            sum += term
            k++
        }
        return 0.5 + density(x) * sum
    }

    /** The x with cdf(x) = p, by bisection followed by Newton steps. */
    fun quantile(p: Double): Double {
        require(p > 0 && p < 1) { "p must be between 0 and 1" }
        var low = -40.0
        var high = 40.0
        repeat(40) {
            val middle = (low + high) / 2
            if (cdf(middle) < p) low = middle else high = middle
        }
        var x = (low + high) / 2
        repeat(3) { x -= (cdf(x) - p) / density(x) }
        return x
    }
}

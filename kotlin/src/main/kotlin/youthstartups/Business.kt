package youthstartups

import kotlin.math.ceil
import kotlin.math.ln

/** Paying customers needed for a monthly revenue. */
fun customersNeeded(monthlyRevenue: Double, price: Double): Double {
    require(price > 0)
    return ceil(monthlyRevenue / price - 1e-9)
}

/** Expected gross profit from one customer who leaves with a fixed chance each month. */
fun lifetimeValue(price: Double, grossMargin: Double, monthlyChurn: Double): Double {
    require(monthlyChurn > 0 && monthlyChurn <= 1)
    return price * grossMargin / monthlyChurn
}

fun paybackMonths(acquisitionCost: Double, price: Double, grossMargin: Double): Double =
    acquisitionCost / (price * grossMargin)

/** Visitors needed to see at least one sale with this certainty, if a share [rate] buys. */
fun visitorsNeeded(rate: Double, certainty: Double = 0.95): Double {
    require(rate > 0 && rate < 1 && certainty > 0 && certainty < 1)
    return ceil(ln(1 - certainty) / ln(1 - rate) - 1e-9)
}

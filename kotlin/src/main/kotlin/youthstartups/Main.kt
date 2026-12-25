package youthstartups

/** One example of every function. */
fun main() {
    println("top share: ${SkewedIncome.fromMedianMean(3000.0, 11400.0).topShare(0.1)}")
    println("median from shares: ${SkewedIncome.fromShares(10000.0, 0.487, 100000.0, 0.943).median}")
    println("customers needed: ${customersNeeded(4200.0, 29.0)}")
    println("lifetime value: ${lifetimeValue(100.0, 0.8, 0.05)}")
    println("payback months: ${paybackMonths(240.0, 100.0, 0.8)}")
    println("visitors needed: ${visitorsNeeded(0.02, 0.95)}")
}

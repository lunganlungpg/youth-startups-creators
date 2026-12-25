package youthstartups

import java.io.File
import kotlin.math.abs
import kotlin.math.max
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue

class FunctionsTest {
    private val functions: Map<String, (List<Double>) -> Double> = mapOf(
        "top_share" to { a -> SkewedIncome.fromMedianMean(a[0], a[1]).topShare(a[2]) },
        "median_from_shares" to { a -> SkewedIncome.fromShares(a[0], a[1], a[2], a[3]).median },
        "customers_needed" to { a -> customersNeeded(a[0], a[1]) },
        "lifetime_value" to { a -> lifetimeValue(a[0], a[1], a[2]) },
        "payback_months" to { a -> paybackMonths(a[0], a[1], a[2]) },
        "visitors_needed" to { a -> visitorsNeeded(a[0], a[1]) },
    )

    @Test
    fun `same values as the Python version`() {
        val rows = File("../results/reference.csv").readLines().drop(1).map { it.split(",") }
        assertEquals(functions.keys, rows.map { it[0] }.toSet())
        for ((name, arguments, value) in rows) {
            val want = value.toDouble()
            val got = functions.getValue(name)(arguments.split(" ").map(String::toDouble))
            assertTrue(abs(got - want) <= 1e-9 * max(1.0, abs(want)), "$name($arguments): $got, not $want")
        }
    }

    @Test
    fun `normal distribution`() {
        assertEquals(0.975, Normal.cdf(1.959963984540054), 1e-14)
        assertEquals(2.866515718791939e-7, Normal.cdf(-5.0), 1e-18)
        assertEquals(Normal.cdf(-2.9999999999), Normal.cdf(-3.0000000001), 1e-11)
        assertEquals(9.865876450376946e-10, Normal.cdf(-6.0), 1e-20)
        for (p in listOf(1e-6, 0.01, 0.5, 0.9, 0.999)) assertEquals(p, Normal.cdf(Normal.quantile(p)), 1e-13)
    }

    @Test
    fun `impossible input is refused`() {
        assertFailsWith<IllegalArgumentException> { SkewedIncome.fromMedianMean(10.0, 5.0) }
        assertFailsWith<IllegalArgumentException> { visitorsNeeded(0.0) }
    }
}

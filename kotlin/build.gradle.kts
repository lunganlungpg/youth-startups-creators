plugins {
    kotlin("jvm") version "2.5.0"
    application
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation(kotlin("test"))
}

kotlin {
    compilerOptions {
        allWarningsAsErrors.set(true)
    }
}

application {
    mainClass.set("youthstartups.MainKt")
}

tasks.test {
    useJUnitPlatform()
    // Written by the Python version; the test compares every value.
    inputs.file("../results/reference.csv")
}

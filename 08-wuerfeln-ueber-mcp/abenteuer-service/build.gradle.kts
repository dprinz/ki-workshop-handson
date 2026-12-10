plugins {
    java
    id("io.quarkus")
}

dependencies {
    implementation(enforcedPlatform("io.quarkus.platform:quarkus-bom:3.40.1"))
    implementation(enforcedPlatform("io.quarkus.platform:quarkus-mcp-server-bom:3.40.1"))

    implementation("io.quarkus:quarkus-rest-jackson")
    // Die MCP-Extension ist schon eingetragen, damit in der Übung niemand an Abhängigkeiten hängen bleibt.
    implementation("io.quarkiverse.mcp:quarkus-mcp-server-http")
}

tasks.withType<JavaCompile> {
    options.encoding = "UTF-8"
    options.release = 21
    options.compilerArgs.add("-parameters")
}

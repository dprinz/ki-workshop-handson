plugins {
    java
    id("io.quarkus")
}

dependencies {
    implementation(enforcedPlatform("io.quarkus.platform:quarkus-bom:3.40.1"))
    implementation(enforcedPlatform("io.quarkus.platform:quarkus-langchain4j-bom:3.40.1"))

    implementation("io.quarkus:quarkus-rest-jackson")
    // Ollama über seine OpenAI-kompatible Schnittstelle, wie AstroPlanner OpenRouter anspricht
    implementation("io.quarkiverse.langchain4j:quarkus-langchain4j-openai")
    // MCP-Client: holt die Tools vom Abenteuer-Service
    implementation("io.quarkiverse.langchain4j:quarkus-langchain4j-mcp")
}

tasks.withType<JavaCompile> {
    options.encoding = "UTF-8"
    options.release = 21
    options.compilerArgs.add("-parameters")
}

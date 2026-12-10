// Ein Gradle-Projekt mit zwei Modulen: In IntelliJ diesen Ordner öffnen, dann sind beide Apps darin.
// Versionen wie in AstroPlanner (Quarkus-Plattform 3.40.1, Gradle 9.7.1), damit der Gradle-Cache sie schon hat.
pluginManagement {
    plugins {
        id("io.quarkus") version "3.40.1"
    }
}

dependencyResolutionManagement {
    repositories {
        mavenCentral()
    }
}

rootProject.name = "wuerfeln-ueber-mcp"

// euer Service: REST-Endpunkt, ab Aufgabe 2 auch MCP-Server (Port 8080)
include("abenteuer-service")
// fertige App mit LangChain4j: Webseite, Sprachmodell, MCP-Client (Port 8081)
include("spielleiter")

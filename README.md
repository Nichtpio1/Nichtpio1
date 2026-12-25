<img src="banner.gif" alt="A pixel night: a cabin by a lake, a floating crystal and the moon" width="100%">

```swift
import Minecraft

struct Nichtpino1: Developer {
    let loves = "GitHub Actions"

    var responsibilities: [Responsibility] {
        [
            .bring(.minecraftJava, to: .iPhone, .iPad),
            .bring(.minecraftJava, to: .android),        // new!
            .drawFaster(with: .metal, shaders: true),
            .stream(from: .iPad, to: .pc),               // and back
            .buildCompanionApps(for: .windows, .mac),
            .celebrate(.christmas, .newYear, .halloween) // the app dresses up
        ]
    }

    func workday() async {
        while true {
            do {
                try await GitHub.actions.build()
                release(.beta)
            } catch {
                print("Build failed")                    // again
                fix(error)
            }
        }
    }
}
```

### What I build

| Project | What it does | Now |
|:--|:--|:--|
| **[Crystall](https://github.com/Nichtpio1/crystall-ios)** | Minecraft: Java Edition on iPhone and iPad | ![Downloads](https://img.shields.io/github/downloads/Nichtpio1/crystall-ios/total?style=flat-square&label=downloads&labelColor=1e1840&color=7a34c4) |
| **[Crystall for Android](https://github.com/Nichtpio1/Crystall-android)** | The same for Android | ![Beta](https://img.shields.io/badge/status-first_beta-b45cff?style=flat-square&labelColor=1e1840) |
| **[Crystall Games](https://github.com/Nichtpio1/crystall-games)** | The engine for more games inside Crystall | ![Stars](https://img.shields.io/github/stars/Nichtpio1/crystall-games?style=flat-square&labelColor=1e1840&color=7a34c4) |
| **[Website](https://nichtpio1.github.io/crystall-ios)** | Get Crystall, also for Windows and Mac | ![Website](https://img.shields.io/website?url=https%3A%2F%2Fnichtpio1.github.io%2Fcrystall-ios&style=flat-square&labelColor=1e1840&up_color=2f6660) |

![Swift](https://img.shields.io/badge/Swift-1e1840?style=flat-square&logo=swift&logoColor=ff9f45)
![Objective-C](https://img.shields.io/badge/Objective--C-1e1840?style=flat-square&logo=apple&logoColor=white)
![Java](https://img.shields.io/badge/Java-1e1840?style=flat-square&logo=openjdk&logoColor=white)
![C#](https://img.shields.io/badge/C%23-1e1840?style=flat-square&logo=dotnet&logoColor=d79bff)
![Python](https://img.shields.io/badge/Python-1e1840?style=flat-square&logo=python&logoColor=ffcf6b)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-1e1840?style=flat-square&logo=githubactions&logoColor=a9b7e0)

<img src="https://raw.githubusercontent.com/Nichtpio1/Nichtpio1/snake/snake.svg" alt="A snake eats my contributions" width="100%">

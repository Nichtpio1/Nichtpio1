<img src="banner.gif" alt="A pixel night: a cabin by a lake, a floating crystal and the moon" width="100%">

```swift
import Minecraft

struct Nichtpino1: Developer {
    let loves = "GitHub Actions"

    var responsibilities: [Responsibility] {
        [
            .bring(.minecraftJava, to: .iPhone, .iPad),
            .bring(.minecraftJava, to: .android),
            .launch(.minecraftJava, on: .windows), // new!
            .openSource(.crystallMetal),           // new!
            .write(.shaders, from: .scratch),
            .stream(from: .iPad, to: .pc),         // and back
            .buildApps(for: .windows, .mac, .linux),
            .celebrate(.christmas, .newYear)
        ]
    }

    func workday() async {
        while true {
            do {
                try await GitHub.actions.build()
                release(.beta)
            } catch {
                print("Build failed") // again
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
| **[Crystall Metal](https://github.com/Nichtpio1/crystall-metal)** | Draws Minecraft with Apple's Metal, with shader packs. Now open source | ![Stars](https://img.shields.io/github/stars/Nichtpio1/crystall-metal?style=flat-square&labelColor=1e1840&color=7a34c4) |
| **[Crystall for Windows](https://github.com/Nichtpio1/crystall-ios/releases/tag/windows)** | A Minecraft launcher for the PC that also talks to your iPad: worlds, mods, streaming | ![Beta](https://img.shields.io/badge/launcher-new-7a34c4?style=flat-square&labelColor=1e1840) |
| **[Crystall for Mac and Linux](https://nichtpio1.github.io/crystall-ios)** | Your iPad's worlds, mods and games on the computer | ![Beta](https://img.shields.io/badge/status-beta-7a34c4?style=flat-square&labelColor=1e1840) |
| **[Crystall for Android](https://github.com/Nichtpio1/Crystall-android)** | Minecraft: Java Edition on Android | ![Version](https://img.shields.io/github/v/release/Nichtpio1/Crystall-android?include_prereleases&label=version&style=flat-square&labelColor=1e1840&color=7a34c4) |
| **[Crystall Games](https://github.com/Nichtpio1/crystall-games)** | The engine for Minecraft Legends and Dungeons inside Crystall | ![Stars](https://img.shields.io/github/stars/Nichtpio1/crystall-games?style=flat-square&labelColor=1e1840&color=7a34c4) |

**[Get Crystall](https://nichtpio1.github.io/crystall-ios)** for iPhone, iPad, Android, Windows, Mac and Linux. Everything is free and open source, and most of the code is written with Claude.

![Swift](https://img.shields.io/badge/Swift-1e1840?style=flat-square&logo=swift&logoColor=ff9f45)
![Objective-C](https://img.shields.io/badge/Objective--C-1e1840?style=flat-square&logo=apple&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-1e1840?style=flat-square&logo=cplusplus&logoColor=8fb8ff)
![Java](https://img.shields.io/badge/Java-1e1840?style=flat-square&logo=openjdk&logoColor=white)
![C#](https://img.shields.io/badge/C%23-1e1840?style=flat-square&logo=dotnet&logoColor=d79bff)
![Python](https://img.shields.io/badge/Python-1e1840?style=flat-square&logo=python&logoColor=ffcf6b)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-1e1840?style=flat-square&logo=githubactions&logoColor=a9b7e0)

<img src="https://raw.githubusercontent.com/Nichtpio1/Nichtpio1/snake/snake.svg" alt="A snake eats my contributions" width="100%">

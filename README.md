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

| Project | What it does | Now&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|:--|:--|:--|
| **[Crystall](https://github.com/Nichtpio1/crystall-ios)** | Minecraft: Java Edition on iPhone and iPad | ![Downloads](https://raw.githubusercontent.com/Nichtpio1/Nichtpio1/snake/ios-downloads.svg) |
| **[Crystall Metal](https://github.com/Nichtpio1/crystall-metal)** | Draws Minecraft with Apple's Metal, with shader packs. Now open source | ![Open source](badges/open-source.svg) |
| **[Crystall for Windows](https://github.com/Nichtpio1/crystall-ios/releases/tag/windows)** | A Minecraft launcher for the PC that also talks to your iPad: worlds, mods, streaming | ![New launcher](badges/new.svg) |
| **[Crystall for Mac and Linux](https://nichtpio1.github.io/crystall-ios)** | Your iPad's worlds, mods and games on the computer | ![Beta](badges/in-beta.svg) |
| **[Crystall for Android](https://github.com/Nichtpio1/Crystall-android)** | Minecraft: Java Edition on Android | ![Beta](badges/in-beta.svg) |
| **[Crystall Games](https://github.com/Nichtpio1/crystall-games)** | The engine for Minecraft Legends and Dungeons inside Crystall | ![Stars](https://raw.githubusercontent.com/Nichtpio1/Nichtpio1/snake/stars.svg) |

**[Get Crystall](https://nichtpio1.github.io/crystall-ios)** for iPhone, iPad, Android, Windows, Mac and Linux. Everything is free and open source, and most of the code is written with Claude.

![Swift](badges/swift.svg)
![Objective-C](badges/objc.svg)
![C++](badges/cplusplus.svg)
![Java](badges/java.svg)
![C#](badges/csharp.svg)
![Python](badges/python.svg)
![GitHub Actions](badges/actions.svg)

<img src="https://raw.githubusercontent.com/Nichtpio1/Nichtpio1/snake/snake.svg" alt="A snake eats my contributions" width="100%">

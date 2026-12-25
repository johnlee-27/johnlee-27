<!--
Two notes for whoever edits this next:
1. Each pair of pictures has to stay on one line. A space between them pushes the second one down.
2. "prefers-color-scheme:dark" is written without a space in the combined rules on purpose.
   GitHub rewrites the version with a space for people who force a theme, which would show the phone picture on a computer.
-->

<p>
<picture><source media="(max-width: 600px) and (prefers-reduced-motion: reduce) and (prefers-color-scheme:dark)" srcset="art/hello-phone-dark-still.webp"><source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="art/hello-phone-light-still.webp"><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/hello-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/hello-phone-light.webp"><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme:dark)" srcset="art/hello-dark-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="art/hello-light-still.webp"><source media="(prefers-color-scheme: dark)" srcset="art/hello-dark.webp"><img src="art/hello-light.webp" width="100%" alt="The word hello, bent from one piece of red jumper wire that ends at a glowing LED. I’m Swarit Khanang, an electronics student in Mumbai. I build circuits and websites."></picture>
<a href="https://tinkreel.netlify.app"><picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/tinkreel-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/tinkreel-phone-light.webp"><source media="(prefers-color-scheme: dark)" srcset="art/tinkreel-dark.webp"><img src="art/tinkreel-light.webp" width="100%" alt="Tinkreel. Paste a hardware reel, get a project you can really build. A small white robot floats apart to show its parts."></picture></a>
<a href="https://venova-kappa.vercel.app"><picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/venova-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/venova-phone-light.webp"><source media="(prefers-color-scheme: dark)" srcset="art/venova-dark.webp"><img src="art/venova-light.webp" width="49.9%" alt="Venova. Finds startups the investors who fit them. Two halves of a boiled egg, one with the yolk and one with the hollow it fits."></picture></a><a href="https://johnlee-27.github.io/EM-1-Mini-Project/"><picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/partial-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/partial-phone-light.webp"><source media="(prefers-color-scheme: dark)" srcset="art/partial-dark.webp"><img src="art/partial-light.webp" width="49.9%" alt="Partial Derivative Visualiser. Type a surface, see its slopes and every step. A plaster saddle with a red and a green curve crossing at one point."></picture></a>
<picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/nitelite-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/nitelite-phone-light.webp"><source media="(prefers-color-scheme: dark)" srcset="art/nitelite-dark.webp"><img src="art/nitelite-light.webp" width="49.9%" alt="NiteLite. A night lamp that comes on in the dark, or at a tap. A breadboard with a light sensor, a MOSFET and a lit LED."></picture><picture><source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/rust-phone-dark.webp"><source media="(max-width: 600px)" srcset="art/rust-phone-light.webp"><source media="(prefers-color-scheme: dark)" srcset="art/rust-dark.webp"><img src="art/rust-light.webp" width="49.9%" alt="Rust In Peace. An Arduino prototype that judges rust by its colour. A steel tombstone marked Fe, half eaten by rust."></picture>
</p>

I'm in my first year of electronics and telecommunication engineering, and I love building hardware with microcontrollers. Most of my projects start in class, at a hackathon or from a video I saved.

| Project | Made with | See it |
|:--|:--|:--|
| **Tinkreel** | JavaScript, three.js, Gemini, Netlify | [Website](https://tinkreel.netlify.app), [code](https://github.com/johnlee-27/Tinkreel) |
| **Venova**, started with team RADIENCE | Next.js, React, Postgres, Vercel | [Website](https://venova-kappa.vercel.app), [code](https://github.com/johnlee-27/StartupBuddy) |
| **Partial Derivative Visualiser** | Plain JavaScript and canvas, with its own algebra engine | [Website](https://johnlee-27.github.io/EM-1-Mini-Project/), [code](https://github.com/johnlee-27/EM-1-Mini-Project) |
| **INFLUX**, with team RADIENCE | JavaScript, Groq, Gemini, ffmpeg | [Code](https://github.com/johnlee-27/Bnb26_RADIENCE_maharashtra_round) |

NiteLite runs on a light sensor, an N-channel MOSFET and an LED, with no microcontroller. Rust In Peace uses an Arduino Uno and a TCS34725 colour sensor. I built both with my college teams.

The resistor under "hello" reads 270 Ω: red, violet, brown. That suits an LED on 5 V, and red and violet happen to stand for 2 and 7, like the end of my username.

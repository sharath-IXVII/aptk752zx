# ECE Reels (cartoon films)
Same way of making as the ENT how-it-works films (`story_KEY.py` lines and sounds, `KEY.py` the moving model, `words_KEY.py` translations), but with a look of its own: the little robot, a river town at sunset, print dots in the shade, glowing lamps, caption cards. Sample first; the rest only after the owner approves. Render: workflow `ece_reel.yml` in sharath11yr/gptk755blend (story, lang) -> branch `reel-preview-KEY` there.
The channel's name GetYr_ECE stands big at the TOP LEFT of every reel (owner, 28 December 2026).
Owner, 28 December 2026: the electricity film is approved. All topics must be about complete electronics, the subject of the ECE channel.
Owner, 27 December 2026: ONE Short a day, the same film in 4 languages (en, hi, te, kn); only electronics topics (digital, analog, parts, circuits). The first film in 4 languages goes to the owner for approval before others are made. Check translations: `check_words.py KEY`, `tools/glyphs.py` (every letter exists in the fonts), `tools/caps.py`, `tools/full.py`.

## Films
| key | topic | state |
|---|---|---|
| power | where electricity comes from | approved by the owner, public 29 December 2026 |
| why | why we need electronics: a lamp that switches itself on in the dark | checked, in films.json since 30 December 2026 |
| add | how a computer adds with 0 and 1 (half adder, staircase circuit) | checked, in films.json since 30 December 2026 |
| diode | the diode as a one-way road: silicon, electrons, holes, the wall, a charger bridge | checked, in films.json since 30 December 2026 |
| charger | the phone charger: two coils, a fast switch, a chip that watches | checked, in films.json since 30 December 2026 |
| capacitor | a bucket for electricity: two plates that never touch, waiting electrons, foils rolled into a can, camera flash | checked, in films.json since 30 December 2026 |
| led | how an LED makes light: a bulb wastes nine parts of ten, an electron falls into a hole and flashes, the height of the fall gives the colour, blue with yellow powder = white | checked, in films.json since 31 December 2026 |
| memory | how a circuit remembers one bit: a push button forgets, a coil pulls a switch that feeds the coil itself, a second button cuts the wire; two parts in a chip hold each other, eight bits = the letter A | checked, in films.json since 31 December 2026 |
| amp | how a whisper gets loud: microphone (skin, coil, magnet), a current too weak for the speaker, a tap in a river, the transistor, the same wave a hundred times bigger | checked, in films.json since 31 December 2026 |
| touch | how a touch screen feels a finger: two strips with glass between them, electrons, the finger pulls some away, a chip counts, a grid of strips, swipe, glove, phone | checked, in films.json since 31 December 2026 |
| radio | how a radio finds its station: electrons swing between a capacitor and a coil, a real swing with pushes at the right moment, an antenna with three stations, the same rhythm wins, the knob, diode, amplifier, speaker | checked, in films.json since 1 January 2027 |
| quiet | headphones that make silence: a speaker shakes the air, a second one does the opposite, a noisy bus, a microphone outside, an amplifier turns the wave upside down, noise + mirror = nothing, a clap gets through, music stays | checked, in films.json since 1 January 2027 |
| fan | the fan regulator: a fan and two wires, a resistor wastes the rest as heat, a capacitor gives everything back, small and bigger capacitor, plain wire, the knob picks one, the wall at home | checked, in films.json since 1 January 2027 |
| pad | charging without a wire: a coil becomes a magnet, a second coil stays dark while it stands still, flips push the electrons, four diodes for the battery, lifted and slid away, a hot key, the message of the phone | checked, in films.json since 1 January 2027 |
| solar | the solar panel: a slice of silicon in the dark, light kicks electrons loose, guest atoms make a push, home through the wire, thin lines, blue coat, sixty cells, a leaf and its shadow | checked, in films.json since 1 January 2027 |
| remote | the TV remote: a lamp, a button, a sensor, light that eyes do not see, the sun disturbs, 38 000 blinks a second, pauses as zero and one, three buttons, the bounce from the ceiling | checked, in films.json since 1 January 2027 |
| stove | the induction stove: a magnet under an iron pan, the magnet spins, electrons run in circles and bump into atoms, a coil instead of the magnet, a clay pot, a copper pan, the glass plate, the chip that misses the pan | checked, in films.json since 2 January 2027 |
| backup | the internet in a power cut: an adapter and a router, the battery changed by hand, both at once (hot), two diodes, the higher voltage wins, the charger chip, the laptop | checked, in films.json since 2 January 2027 |
| smoke | the smoke detector: a lamp and a sensor face to face, then around the corner, grains that scatter the light, transistor and siren, an insect, a chip that looks again, short flashes, the test button | drawing, not yet in films.json |
| pulse | the heartbeat in a watch: a green lamp and a sensor on the skin, blood swallows green light, a tiny dip with every beat, the amplifier removes the steady part, the sun leaks in and the lamp blinks, from dip to dip, the loose strap | drawing, not yet in films.json |
| road | the traffic light that feels a car: a coil under the road, a capacitor, the steady swing, the field, the metal floor pushes back, the swing gets faster, the chip counts, a person, a bicycle on the cut line | drawing, not yet in films.json |

Next: topics of the Digital and Analog playlists.
A film is posted only when its key stands in `films.json` and `film-KEY` in sharath11yr/gptk755blend holds en, hi, te and kn.
`self.day` in a film: 1 noon, 0 sunset, -1 night.

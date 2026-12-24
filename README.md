# The Detective Conan Archival Project

Rather than providing videos, this is a comprehensive script to watch Detective Conan for English viewers .

Note that these are all remasters. The remasters are significantly higher quality but come at the cost of file size and some artifacts. The file size is ~1.2 TB for the entire series.

## Legal Notice
To denote, this is for archival purposes only. We are not promoting piracy and it is illegal under international law. Please keep this in mind when running this script that you must have a license from the official sources and depending on that license from the streaming provider you may or may not distribute these EPs in any capacity.

## Acronyms
- **BB** = BiliBili  
- **CR** = Crunchyroll  
- **NF** = Netflix  
- **JP** = Japan  
- **ER** = Erai-Raws
- **Eva** = Known encoder for high-quality Detective Conan releases.

## Series Remasters
### [ER] Detective Conan Remastered 001-123
- CR subs, good quality.
  
### [NFJP] Episodes 124–213

These episodes use resynced BiliBili subtitles and fan subtitles. Translation quality is poor. Currently in a work in progress for in-house.

### [NFJP] Episodes 214–693 · In-house English subtitles

Use Netflix Japan for the entire range until the Bluerays remasters come out in HQ.

We spent months correcting some of the HuluJP lines (note these map back to HuluJP but have be significantly corrected timing wise). This doesn't
fix translation issues or fast syllables. 

**Hulu Japan next-ep preview subtitles are coming soon.** Preview chapter markers are already included where available.

The script writes a separate `.remaster.mkv` with one English ASS track and the matching opening and ending chapters. Episode 425 keeps its existing chapters. To process a single file with Python and FFmpeg on your PATH, run one of these commands from the repository root.

```powershell
py source/apply_chapters.py nfjp 589 "Detective Conan Remastered 0589 [1080p].mkv" --remaster
py source/apply_chapters.py hulu 589 "Hulu S15E589.mkv" --remaster
```

#### NFJP video notes

- Eva noted issues:
  - AI Artifacts (Ep 284+): From episode 284 onwards, Netflix utilizes AI upscaling which introduces sharpening artifacts and haloing around lineart.
  - Missing Content: These sources do not contain "Next Episode Previews."
  - Ep 515-521: May contain "Anime 7" branding/logos in the intro or preview segments.
  - Ep 520: Missing the "Final Joke" segment (contains only the hint).
  - Broadcast Artifacts: Some episodes retain TV broadcast glitches at the very start or end of the file.

   
### [BB] Detective Conan 694-753
- Bad translations.
- Eva noted issues:
  - This source suffers from "wacky decimation" (frame pacing issues) and heavy compression.
  - The top-right "Conan" station logo is masked using DVD or Catalan/Galician sources where possible.

### [ER] Detective Conan (Netflix JP) 754-1188
- CR subs, good quality.
- Eva noted issues:
  - The source has a noticeable green tint from 754-864. The script applies color correction to match the Bilibili color profile.
  - Artifacts (Ep 880-904): Some episodes in this range suffer from horizontal bar artifacts.

## Notes on Remasters
There is a current English dub effort going on. The new episodes that are dubbed are:  
1-5, 7, 10, 43, 48-49, 57-58, 76, 128-129, 162, 170-171, 176-178, 188-193, 219, 226-227, 230-231, 242, 258-259, 277-280, 286-288, 307-311, 335-336, 338-341, 345-347, 371-372, 385-387, 425, 429-430, 462-465, 484-485

Dub availability does not change subtitle selection for episodes 214–693.

## Detective Conan Movies

**Legend:**
*   **n/a** = No alignment (Doesn't conflict with main storylines; can be watched independently).
*   **Watch Order** = Recommended watch order for the series.

### Subtitles (Main Collection)

**Release Sources:**
*   **Movies 1-23**: Eva + Wave
*   **Movie 24**: Ah-le-le
*   **Movie 25**: Anonymous
*   **Movie 26**: Silverbullet + Fabre + Eva
*   **Movie 27**: Wave + BTT
*   **Movie 28**: Eva + Rudy + Wave + Avico + SOFCJ


| No. | Title | Download | Recommended Watch Order | Alignment / Notes |
| :---: | :--- | :--- | :--- | :--- |
| 01 | **The Time-Bombed Skyscraper** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 54 | n/a |
| 02 | **The Fourteenth Target** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 97 | n/a |
| 03 | **The Last Wizard of the Century** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 218 | |
| 04 | **Captured in Her Eyes** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 186 | n/a |
| 05 | **Countdown to Heaven** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 231 | |
| 06 | **The Phantom of Baker Street** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 275 | n/a |
| 07 | **Crossroad in the Ancient Capital** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 315 | |
| 08 | **Magician of the Silver Sky** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 356 | |
| 09 | **Strategy Above the Depths** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 396 | n/a |
| 10 | **The Private Eyes' Requiem** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 434 | n/a |
| 11 | **Jolly Roger in the Deep Azure** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 470 | n/a |
| 12 | **Full Score of Fear** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 504 | n/a |
| 13 | **The Raven Chaser** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 530 | |
| 14 | **The Lost Ship in the Sky** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 570 | |
| 15 | **Quarter of Silence** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 610 | n/a |
| 16 | **The Eleventh Striker** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 651 | n/a |
| 17 | **Private Eye in the Distant Sea** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 694 | n/a |
| 18 | **Dimensional Sniper** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 783 | |
| 19 | **Sunflowers of Inferno** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 774 | n/a |
| 20 | **The Darkest Nightmare** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 813 | |
| 21 | **The Crimson Love Letter** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 855 | n/a |
| 22 | **Zero the Enforcer** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 898 | |
| 23 | **The Fist of Blue Sapphire** | [Nyaa Link](https://nyaa.si/view/1573183) | After Ep 936 | n/a |
| 24 | **The Scarlet Bullet** | [Nyaa Link](https://nyaa.si/view/1600960) | After Ep 1002 | |
| 25 | **The Bride of Halloween** | [Nyaa Link](https://nyaa.si/view/1864836) | After Ep 1040 | |
| 26 | **Black Iron Submarine** | [Nyaa Link](https://nyaa.si/view/1748824) | After Ep 1080 | |
| 27 | **The Million-dollar Pentagram** | [Nyaa Link](https://nyaa.si/view/1904388) | After Ep 863 | n/a |
| 28 | **One-eyed Flashback** | [Nyaa Link](https://nyaa.si/view/2050063) | After Ep 850 | n/a |
| 29 | **Fallen Angel of the Highway** | [Nyaa Link](https://nyaa.si/view/2189826) | After Ep 1045 |

### English Dubs

**Release Sources:**
*   **Movies 1-6**: Nyaa (Funimation)
*   **Movies 19-24**: TekkenQ8
*   **Movie 25**: Anonymous
*   **Movie 26**: varyg1001

| Movie | Download |
| :---: | :--- |
| **01-06** | [Nyaa Link](https://nyaa.si/view/645282) |
| **19** | [Nyaa Link](https://nyaa.si/view/1547217) |
| **20** | [Nyaa Link](https://nyaa.si/view/1547216) |
| **21** | [Nyaa Link](https://nyaa.si/view/1547214) |
| **22** | [Nyaa Link](https://nyaa.si/view/1547211) |
| **23** | [Nyaa Link](https://nyaa.si/view/1547209) |
| **24** | [Nyaa Link](https://nyaa.si/view/1547208) |
| **25** | [Nyaa Link](https://nyaa.si/view/1864836) |
| **26** | [Nyaa Link](https://nyaa.si/view/2010762) |

## Sources / Credits

### Videos
- [Erai-Raws] 001-123 https://nyaa.si/view/1539508
- [Fabre-Raw-NFJP] 124-723 https://nyaa.si/view/1939397  
- [Fabre-Raw-BB] 453-753 https://nyaa.si/view/1502227  
- [Fabre-Raw-NFJP] 724-762 https://nyaa.si/view/1916924
- [Erai-Raws] 754-1132 https://nyaa.si/view/1862421

### Subtitles
- [Fabre-Raw-BB-Subs] 124-213, 694-723 https://nyaa.si/view/1907075
- [DC-Fan-Subs] 0-757 https://github.com/x-cord/conan 
- [DC-Fan-Subs-Pull-15] 0-757 https://github.com/SkinnerK/conan/tree/master

## Other Sources
- [Case-Closed] 001-130 https://nyaa.si/view/645282 (The funimation dub)
- [DVDRJ2] 001-502 https://nyaa.si/view/836765 (The OG DVDs)
- [Eva-Movies-01-23] https://nyaa.si/view/1573183 (Bili WEB-DL)
- [Anonymous-CR] 001-123 https://nyaa.si/view/1421295  (Messed up AR 1920x1080 instead of 1440x1080)
- [Fabre-Raw-CR-USA] Dubbed EP https://nyaa.si/view/2040031  (Only watch if you like the dub. Aggressive vibrant colors)

## Specials
- [Magic Kaito] https://nyaa.si/view/1623648
- [Magic Kaito 1412] https://nyaa.si/view/1087618

### Projects
- [ffmpeg] https://git.ffmpeg.org/ffmpeg.git  
- [ffsubsync] https://github.com/smacke/ffsubsync

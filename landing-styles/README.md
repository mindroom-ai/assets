# Landing page styles

<p align="center">
  <img src="previews/overview.webp" alt="Twelve versions of the opening screen of mindroom.chat" width="900" />
</p>

Twelve versions of the opening screen of [mindroom.chat](https://mindroom.chat), kept so that none of them gets lost. All of them build on the logo: a house in the shape of an M, with rooms and a cube in the middle. From version 1 on, the small glowing cube in a room stands for an agent.

Version 0 was built for the website. Versions 1 to 11 are rough mock-ups of the first screen, 1440 × 900 pixels, made in December 2026. Their buttons do nothing, and there is no phone version.

## The versions

Click an image to open it at full size.

| | |
| :---: | :---: |
| [<img src="previews/00-glass-house-light.webp" width="400" alt="Glass house, light page" />](screens/00-glass-house-light.jpg)<br>**0 Glass house**<br>The logo as a house of glass by the sea, by day and by night. The website shows this one. | [<img src="previews/00-glass-house-dark.webp" width="400" alt="Glass house, dark page" />](screens/00-glass-house-dark.jpg)<br>**0 Glass house, dark page** |
| [<img src="previews/01-cross-section-light.webp" width="400" alt="Cross-section, light page" />](screens/01-cross-section-light.jpg)<br>**1 Cross-section**<br>An architect's section through the M: an agent in every room, bridges to Slack and Telegram, your own server in the cellar. The dark page is the same drawing as a blueprint. | [<img src="previews/01-cross-section-dark.webp" width="400" alt="Cross-section, dark page" />](screens/01-cross-section-dark.jpg)<br>**1 Cross-section, dark page** |
| [<img src="previews/02-print.webp" width="400" alt="Print" />](screens/02-print.jpg)<br>**2 Print**<br>Four flat inks. The command and the buttons are rooms too, and a yellow square is an agent. | [<img src="previews/03-wooden-model.webp" width="400" alt="Wooden model" />](screens/03-wooden-model.jpg)<br>**3 Wooden model**<br>An architect's model on a plain colour, lit by its agents. |
| [<img src="previews/04-tiles.webp" width="400" alt="Tiles" />](screens/04-tiles.jpg)<br>**4 Tiles**<br>Delft blue, and in the picture only the agents are yellow. The grid of the wall is the grid of the page. | [<img src="previews/05-mind.webp" width="400" alt="The mind" />](screens/05-mind.jpg)<br>**5 The mind**<br>The name taken literally, as a wall chart from around 1930. |
| [<img src="previews/06-chat-rooms.webp" width="400" alt="Chat rooms" />](screens/06-chat-rooms.jpg)<br>**6 Chat rooms**<br>Pixel rooms like the chat worlds of around 2000. | [<img src="previews/07-impossible-house.webp" width="400" alt="Impossible house" />](screens/07-impossible-house.jpg)<br>**7 Impossible house**<br>An engraving with stairs that can't exist. The agents are its only colour. |
| [<img src="previews/08-stained-glass.webp" width="400" alt="Stained glass" />](screens/08-stained-glass.jpg)<br>**8 Stained glass**<br>The logo's glass taken literally, with daylight behind it. | [<img src="previews/09-dutch-square.webp" width="400" alt="Dutch square" />](screens/09-dutch-square.jpg)<br>**9 Dutch square**<br>The glass house, moved from the sea to a square in an old Dutch town. |
| [<img src="previews/10-nine-painters-light.webp" width="400" alt="Nine painters, light page" />](screens/10-nine-painters-light.jpg)<br>**10 Nine painters**<br>The same square, with every room by another Dutch hand: Delft blue, Van Gogh, Mondrian, a comic, a flower piece, impossible stairs, Rembrandt, Vermeer, and stained glass in the cube. | [<img src="previews/10-nine-painters-dark.webp" width="400" alt="Nine painters, dark page" />](screens/10-nine-painters-dark.jpg)<br>**10 Nine painters, dark page** |
| [<img src="previews/11-five-rooms-light.webp" width="400" alt="Five rooms, light page" />](screens/11-five-rooms-light.jpg)<br>**11 Five rooms**<br>One painter and only five rooms, as in the logo. One person and one light in each, and a cube with nine equally long edges. | [<img src="previews/11-five-rooms-dark.webp" width="400" alt="Five rooms, dark page" />](screens/11-five-rooms-dark.jpg)<br>**11 Five rooms, dark page** |

## Files

| Path | What it is |
| --- | --- |
| [`screens/`](screens) | The sixteen screens above. |
| [`pages/`](pages) | Versions 1 to 11 as web pages. Open one in a browser; the fonts come from Google Fonts. `build.py` writes the pages, and `shoot.cjs` takes the screenshots. |
| [`pictures/`](pictures) | The finished pictures that the pages show, at full size. |
| [`originals/`](originals) | The pictures before the repairs below, exactly as the models returned them. The three of the glass house are the finished paintings: day, night, and the bay at the end of the page. |
| [`references/`](references) | The images that were sent along with the prompts, and the first versions of three pictures. |
| [`prompts.json`](prompts.json) | The prompts, with their models and references. |
| [`scripts/prepare.py`](scripts/prepare.py) | Makes the pictures in `pictures/` from `originals/`, and draws the pixel logo. |

## How they were made

The pictures are AI-generated. Nano Banana 3 painted version 9, and GPT Image 2.6 Sunburst painted all the others. Only the takes that were used are kept here. After that, some pictures were repaired by hand:

- **Glass house:** its rooms were repainted one by one. The prompts for that aren't kept here.
- **Cross-section:** the footbridges moved up to the height of a floor and got doorways. The blueprint is computed from the same drawing.
- **Wooden model and stained glass:** one person in each got legs, and the plain background grew to make room for the headline.
- **Print:** the tint of the paper was taken out.
- **Impossible house:** the whole picture was made 0.4% brighter.
- **Tiles:** the wall got more tiles at the sides and on top, and became whiter.
- **Nine painters:** two window bars that ran on into the sky were taken out.
- **Five rooms:** the cube was bent onto an exact one, because the painted one was slightly too tall.

Regeneration can match the style but will not reproduce identical pixels.

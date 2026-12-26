# Landing page styles

<p align="center">
  <img src="previews/overview.webp" alt="Twelve versions of the opening screen of mindroom.chat" width="900" />
</p>

Twelve versions of the opening screen of [mindroom.chat](https://mindroom.chat), kept so that none of them gets lost. All of them build on the logo: a house in the shape of an M, with rooms and a cube in the middle. From version 1 on, the small glowing cube in a room stands for an agent.

Version 0 was built for the website. Versions 1 to 11 are rough mock-ups of the first screen, 1440 × 900 pixels, made in December 2026. Their buttons do nothing, and there is no phone version.

## The versions

Click an image to open it at full size.

<table>
<tr>
<td width="50%" valign="top"><a href="screens/00-glass-house-light.jpg"><img src="previews/00-glass-house-light.webp" alt="Glass house, light page" /></a><br /><b>0 Glass house</b><br />The logo as a house of glass by the sea, by day and by night. The website shows this one.</td>
<td width="50%" valign="top"><a href="screens/00-glass-house-dark.jpg"><img src="previews/00-glass-house-dark.webp" alt="Glass house, dark page" /></a><br /><b>0 Glass house, dark page</b></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/01-cross-section-light.jpg"><img src="previews/01-cross-section-light.webp" alt="Cross-section, light page" /></a><br /><b>1 Cross-section</b><br />An architect's section through the M: an agent in every room, bridges to Slack and Telegram, your own server in the cellar. The dark page is the same drawing as a blueprint.</td>
<td width="50%" valign="top"><a href="screens/01-cross-section-dark.jpg"><img src="previews/01-cross-section-dark.webp" alt="Cross-section, dark page" /></a><br /><b>1 Cross-section, dark page</b></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/02-print.jpg"><img src="previews/02-print.webp" alt="Print" /></a><br /><b>2 Print</b><br />Four flat inks. The command and the buttons are rooms too, and a yellow square is an agent.</td>
<td width="50%" valign="top"><a href="screens/03-wooden-model.jpg"><img src="previews/03-wooden-model.webp" alt="Wooden model" /></a><br /><b>3 Wooden model</b><br />An architect's model on a plain colour, lit by its agents.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/04-tiles.jpg"><img src="previews/04-tiles.webp" alt="Tiles" /></a><br /><b>4 Tiles</b><br />Delft blue, and in the picture only the agents are yellow. The grid of the wall is the grid of the page.</td>
<td width="50%" valign="top"><a href="screens/05-mind.jpg"><img src="previews/05-mind.webp" alt="The mind" /></a><br /><b>5 The mind</b><br />The name taken literally, as a wall chart from around 1930.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/06-chat-rooms.jpg"><img src="previews/06-chat-rooms.webp" alt="Chat rooms" /></a><br /><b>6 Chat rooms</b><br />Pixel rooms like the chat worlds of around 2000.</td>
<td width="50%" valign="top"><a href="screens/07-impossible-house.jpg"><img src="previews/07-impossible-house.webp" alt="Impossible house" /></a><br /><b>7 Impossible house</b><br />An engraving with stairs that can't exist. The agents are its only colour.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/08-stained-glass.jpg"><img src="previews/08-stained-glass.webp" alt="Stained glass" /></a><br /><b>8 Stained glass</b><br />The logo's glass taken literally, with daylight behind it.</td>
<td width="50%" valign="top"><a href="screens/09-dutch-square.jpg"><img src="previews/09-dutch-square.webp" alt="Dutch square" /></a><br /><b>9 Dutch square</b><br />The glass house, moved from the sea to a square in an old Dutch town.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/10-nine-painters-light.jpg"><img src="previews/10-nine-painters-light.webp" alt="Nine painters, light page" /></a><br /><b>10 Nine painters</b><br />The same square, with every room by another Dutch hand: Delft blue, Van Gogh, Mondrian, a comic, a flower piece, impossible stairs, Rembrandt, Vermeer, and stained glass in the cube.</td>
<td width="50%" valign="top"><a href="screens/10-nine-painters-dark.jpg"><img src="previews/10-nine-painters-dark.webp" alt="Nine painters, dark page" /></a><br /><b>10 Nine painters, dark page</b></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="screens/11-five-rooms-light.jpg"><img src="previews/11-five-rooms-light.webp" alt="Five rooms, light page" /></a><br /><b>11 Five rooms</b><br />One painter and only five rooms, as in the logo. One person and one light in each, and a cube with nine equally long edges.</td>
<td width="50%" valign="top"><a href="screens/11-five-rooms-dark.jpg"><img src="previews/11-five-rooms-dark.webp" alt="Five rooms, dark page" /></a><br /><b>11 Five rooms, dark page</b></td>
</tr>
</table>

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

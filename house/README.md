# Painted house

<p align="center">
  <a href="day.png"><img src="previews/day.webp" alt="A house on a hillside in the early morning, cut open to show its rooms" width="800" /></a>
</p>

Ten paintings made for the [MindRoom website](https://mindroom.chat), at full size. They show one house: cut open by day and by night, seven of its rooms up close, and the outside at dusk. The style matches the [painted agent avatars](../avatars/painted/README.md).

## Gallery

Click an image to open its full-size PNG.

| | |
| :---: | :---: |
| [<img src="previews/day.webp" width="400" alt="The house cut open by day" />](day.png)<br>**Day** | [<img src="previews/night.webp" width="400" alt="The house cut open at night" />](night.png)<br>**Night** |
| [<img src="previews/attic.webp" width="400" alt="The attic" />](attic.png)<br>**Attic** | [<img src="previews/workshop.webp" width="400" alt="The workshop" />](workshop.png)<br>**Workshop** |
| [<img src="previews/hall.webp" width="400" alt="The telephone hall" />](hall.png)<br>**Hall** | [<img src="previews/living-room.webp" width="400" alt="The living room" />](living-room.png)<br>**Living room** |
| [<img src="previews/front-door.webp" width="400" alt="The front door from inside" />](front-door.png)<br>**Front door** | [<img src="previews/bedroom.webp" width="400" alt="The bedroom" />](bedroom.png)<br>**Bedroom** |
| [<img src="previews/cellar.webp" width="400" alt="The cellar" />](cellar.png)<br>**Cellar** | [<img src="previews/dusk.webp" width="400" alt="The house from outside at dusk" />](dusk.png)<br>**Dusk** |

## Files

| File | Pixels | Painting |
| --- | --- | --- |
| [`day.png`](day.png) | 3260 × 1610 | The house cut open, early in the morning. The left half is open sky and hills, with room for a headline. |
| [`night.png`](night.png) | 3260 × 1610 | The same view at night, with the lamps lit. It lines up with `day.png` to within a pixel, so one can fade into the other. |
| [`attic.png`](attic.png) | 2304 × 1728 | A trunk full of journals and letters, and a telescope. |
| [`workshop.png`](workshop.png) | 2304 × 1728 | Tools on a pegboard, and two jigsaw pieces that fit together. |
| [`hall.png`](hall.png) | 2304 × 1728 | Five telephones wired to one switchboard. |
| [`living-room.png`](living-room.png) | 2304 × 1728 | Two armchairs, tea for two, a laptop, and a sleeping cat. |
| [`front-door.png`](front-door.png) | 2304 × 1728 | A locked door, a board of keys, and sealed letters. |
| [`bedroom.png`](bedroom.png) | 2304 × 1728 | Closed curtains, a quilted bed, and a diary with its key. |
| [`cellar.png`](cellar.png) | 3024 × 1296 | A laptop on a table, connected to a small computer and a pair of server cabinets. |
| [`dusk.png`](dusk.png) | 3024 × 1296 | The whole house from outside, with its windows lit. |

The website uses compressed copies. It leaves off the beam at the top of the cellar, and stretches the dusk sky downwards so text on it stays readable.

## How they were made

The paintings are AI-generated. [prompts.json](prompts.json) has every prompt, with the models and the images that went with it.

- **Day:** GPT-5.4 Image 2 painted a first version, then repainted it with the whole house in view. A sheet of the painted avatars set the style.
- **Night:** two models relit the finished day painting from the same prompt. `night.png` mixes the results: 62% Nano Banana 3 and 38% GPT-5.4 Image 2.
- **Day and night, afterwards:** the landscape was mirrored 700 pixels to the left, the sky was continued 170 pixels upwards, and the grey tea towel in the kitchen became striped linen.
- **Rooms, cellar and dusk:** GPT-5.4 Image 2 painted each one with the day painting as its example. These files are exactly what the model returned.

Running a prompt again gives a painting in the same style, never the same painting.

# Anuncios en vídeo con Claude Code y ElevenLabs, con tus propias grabaciones

[Read it in English](README.md)

![97 anuncios en vídeo en ocho días, a 0,84 € cada uno, hechos con un skill de Claude Code y voces de ElevenLabs](docs/cover.png)

Seguramente tienes el móvil lleno de vídeos y un anuncio que funciona. Este **skill de Claude Code** los convierte en una tanda de anuncios verticales para Meta, Instagram Reels y TikTok, con **voces de ElevenLabs** y una página donde tu equipo vota cada versión.

Sale de un proyecto real. En ocho días hice 97 anuncios distintos para [la tienda de miel de mi familia](https://dulcimelis.com/), sin grabar nada nuevo ni abrir un editor de vídeo. Me quedé con 77.

**[Instalarlo](#instalación)** · **[Ver qué costó cada anuncio](examples/dulcimelis/COSTS.md)** · **[Ver cómo lo hicimos](examples/dulcimelis/README.md)** (en inglés)

## Cuatro anuncios hechos con este proceso

![Cuatro anuncios de una tienda de miel: un bote que cuenta su historia, «No compres nuestra miel si tienes prisa», de la flor al bote y un verdadero o falso](docs/video-ads-examples.gif)

Un bote que cuenta su historia. «No compres nuestra miel si tienes prisa». El viaje de la flor al bote. Un verdadero o falso. Son de la misma tienda, comparten muchas grabaciones y ninguno se parece a los demás.

## Por qué usarlo

- **Tu producto es real, y tus anuncios también.** Trabaja con tus vídeos. No crea avatares, actores ni lugares con IA.
- **Empieza por lo que ya vende.** Primero hace comienzos nuevos para tu mejor anuncio y después formatos distintos.
- **Oyes la voz antes de pagarlas todas.** Prueba guiones y voces en un anuncio, y te enseña los créditos antes de gastar ninguno.
- **Las opiniones no se pierden en un chat.** Tu equipo mira, vota y comenta en una página, y Claude lo usa en la siguiente ronda.
- **Sabes qué ha costado cada anuncio.** Tokens, créditos y dinero, uno por uno.

## Cómo funciona

![Cinco pasos: tus vídeos, guiones, voces, montaje y revisión, y los comentarios pasan a la siguiente ronda](docs/how-it-works.png)

Empiezas con cinco anuncios, no con cien. El skill se para y te pregunta antes de afirmar algo, elegir una voz, gastar créditos, descartar un anuncio o publicar.

## Una página para revisar los anuncios con tu equipo

![Página de votos con tres anuncios, botones para cambiar de voz, corazones para marcar favoritos, un botón para descartar y un cuadro de comentarios](docs/review-page.jpg)

Si solo te llevas una cosa, que sea esta página. Cada persona compara voces en el mismo vídeo, marca sus favoritos y dice qué cambiaría. Funciona en el móvil y no hace falta crear una cuenta.

*La página que crea el skill, con tres de nuestros anuncios y comentarios de ejemplo.*

## Lo que costó hacer 97 anuncios

| | Consumo | Valor |
|---|---|---|
| Claude (Opus 5.6) | 101,7 millones de tokens | 76,02 € |
| ElevenLabs (Eleven v4) | 28.579 créditos | 5,61 € |
| **Total** | | **81,63 €** |
| **Por anuncio** | | **0,84 €** |

Los totales están medidos y el reparto entre anuncios es una estimación. La cifra de Claude es lo que costarían los tokens a precio de API. No incluye mi tiempo, las grabaciones que ya teníamos ni la inversión en publicidad.

## Instalación

Necesitas [Claude Code](https://code.claude.com/docs), Python 3.9 o posterior, ffmpeg y una cuenta de [ElevenLabs](https://elevenlabs.io/) con clave de API.

```bash
git clone https://github.com/nestor-mb/video-ads-skill ~/.claude/skills/video-ads
pip install -r ~/.claude/skills/video-ads/requirements.txt
export ELEVENLABS_API_KEY=...   # en tu terminal, nunca en el chat ni en un archivo del proyecto
```

Abre Claude Code en la carpeta de tus vídeos y pídele:

```text
Usa el skill video-ads. Vendo jabón artesano en ejemplo.com y mis vídeos están en esta carpeta.
Nuestro mejor anuncio es ganador.mp4. Empieza con cinco anuncios.
```

## Preguntas

### ¿Claude puede hacer anuncios en vídeo?

Claude escribe los guiones y el código que monta tus vídeos. ElevenLabs crea las voces y ffmpeg lo junta todo. Tú pones las grabaciones y decides qué vale.

### ¿Genera vídeos UGC o avatares con IA?

No. Monta lo que tú has grabado. Si te faltan imágenes, te dice qué grabar.

### ¿Los anuncios van a vender?

Eso no lo puede prometer nadie. Publica unos pocos gratis, compáralos y paga solo por los que funcionen.

## Estado

Es la primera versión. He probado el montaje y la página de votos con vídeos de prueba y audio simulado, pero no el proceso completo con llamadas reales a ElevenLabs desde este repo. Si algo falla, [abre una incidencia](https://github.com/nestor-mb/video-ads-skill/issues).

## Quién lo ha hecho

Soy [Néstor Montilla](https://nestormontilla.com/), growth manager, y llevo la tienda online de Dulcimelis desde 2016. Lo he hecho con Claude.

Si te ayuda a hacer tus cinco primeros anuncios, deja una estrella para que otros lo encuentren.

El código tiene [licencia MIT](LICENSE). Las imágenes, los vídeos y la marca Dulcimelis no están incluidos.

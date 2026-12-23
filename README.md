# ELYNDRA

A small mobile 3D world for two players. Single file: `index.html`.

## Play together
1. Both open the game in Safari.
2. Player 1: type a nickname, **Create our world**, **Copy invite link**, send it.
3. Player 2: open the link, type a nickname, **Join world**.

## How the connection works
Positions are encrypted with a key taken from the invite code and relayed through the free public
server `broker.emqx.io`. It has no uptime guarantee. Keep the invite link private.

## Changelog
- Two-player mode: shared world, shared car with passenger seat, emotes, shared stars, lighthouse fireworks.
- First version: The Living Coast (single player).
- Elyn City: bridge from the island, streets, towers, park, café, Ferris wheel for two, traffic and pedestrians (tested by simulation only).

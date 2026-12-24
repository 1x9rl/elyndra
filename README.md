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
- V2.0 "The Living Universe": smooth passenger sync, seat switching, car doors/suspension/interior, inside camera, new characters, hair and glasses, four graphics profiles, reconnect handling. Both phones must run V2. Previous version kept in `v1/`.

## V2 test checklist (two iPhones, not yet run on real devices)
1. Both open the game and refresh. Title says V2.
2. One creates, the other joins: both show Together.
3. Walk and check both move smoothly.
4. Driver enters, partner presses Ride.
5. Drive and turn: partner stays in the seat.
6. Camera button: try Inside view.
7. Stop. Driver exits, partner presses Switch seat and drives.
8. Passenger cannot get out while moving.
9. Turn off internet for 10 seconds, turn it on: you reconnect.
10. Visit city, Ferris wheel, collect a star: both see it.

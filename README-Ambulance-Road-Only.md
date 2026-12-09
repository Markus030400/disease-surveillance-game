# Disease Surveillance - Road-Only Ambulance Fix

This update replaces only `index.html` in the existing `disease-surveillance-game` GitHub repository. The live Render URL and multiplayer server remain unchanged.

## What was wrong

An earlier version drew a second ambulance inside the ambulance station building, alongside the active hospital-frontage ambulance. That made the station vehicle look like it was driving through the building. There were also route changes layered across multiple previous city revisions.

## What is fixed

- Exactly one visible active ambulance now drives in the city.
- The garage is shown empty while the vehicle is on patrol.
- The hospital-frontage driving loop uses the same roadway coordinates as the rendered map, and pauses briefly at the drop-off zone.
- A built-in route audit samples the rotated vehicle's corners against road and building locations.
- Original case stories, NPCs, hospital wards, school, market, city facilities, mobile controls, and multiplayer support are unchanged.

## Updating the live game

1. Extract the GitHub Update ZIP.
2. Open https://github.com/Markus030400/disease-surveillance-game.
3. Replace the top-level `index.html` with the included updated `index.html` and commit the change to `main`.
4. If Render Auto-Deploy is enabled, the connected service will redeploy. Otherwise deploy the latest commit manually.
5. Refresh Chrome or Safari after deployment. If a cached version appears, close and reopen the tab or refresh with cache cleared.

**Note:** Publishing a new game version restarts the multiplayer service and can disconnect active rooms. Publish between training sessions.

## Browser testing performed

- JavaScript syntax check passed.
- Chromium desktop and simulated Android portrait/landscape layouts passed with no page errors.
- A 1,440-sample rotated-vehicle route audit passed without road or building intersections.
- 21 stories / 420 cases, hospital access with six patient beds, school students, and market investigation stations were checked.

Physical iPhone and Android testing has not been completed.

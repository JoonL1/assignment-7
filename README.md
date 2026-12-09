missile shield / extensions
===========================
authors: joon lee (jl4875) + richard li (rl998)

how to play
-----------
open a terminal in the folder that contains shield then run:

    python3 shield

press s to play classic mode (easy.json by default).
press c for the endless night post campaign.
the start menu stays open until you choose either s or c.

other wave files
----------------
run any of these commands from the same folder:

    python3 shield nightpost_calm.json
    python3 shield nightpost.json
    python3 shield nightpost_campaign.json

then press s at the menu to play the wave that you chose.
if you press c it always opens the endless campaign instead.

nightpost_calm.json: a slower custom wave with the extra tools.
nightpost.json: a harder custom wave with the extra tools.
nightpost_campaign.json: 3 rounds and then harder repeats.

controls
--------
arrow keys    move the target that you use to aim
1 / 2 / 3     fire from the left, middle, or right silo
              each shot costs 1 rocket from the silo that you chose
p             pause
r             resume if paused or restart after the final results
n or r        complete the score tally and go to the next campaign round
              these keys skip any items that the score has not counted yet
m             return to the main menu from pause or results
v             turn sound on or off
              the mute choice stays the same across campaign rounds

night post also has these controls:

f             show or hide the bomb forecasts
b             save the current aim position (up to 3 positions)
tab           move the target to the next position that was saved
x             clear the saved aim positions
space         hold to slow nearby bombs then release to recharge

extensions
----------
1. sound effects
   sound effects play for rocket launches, explosions, bomb hits and aircraft.
   the sounds come from the supplied wav files. rockets and cities have
   diffrent sounds and the v key mutes/unmutes sound effects.
   if the audio device or a sound file fails the game still runs.

2. animated score
   after a wave the game counts the rockets and cities that are left.
   each rocket is worth 5 points and each city that survives gets 100 points.
   the pictures of rockets and cities pulse as the counts increase. the final
   results number also increases to show the total score of the player.
   if all cities are lost the tally still counts any rockets that are left.
   the rocket count includes the ammo in all 3 silos at the end of a wave.

3. multiple waves + personal best
   the campaign has 3 rounds and harder repeats.
   cities that are destroyed in 1 round stay destroyed in later rounds.
   the cities that survive and the total score pass into the next round.
   the game saves the best score in Data/highscore.txt if possible.
   a city that is already destroyed does not return in a later round.

4. extra enemies (campaign only)
   planes cross the screen and drop bombs at diffrent times.
   the picture of each plane faces the direction of travel.
   drones dive/climb and change the direction of travel.
   satellites hover and each has orders for at least 3 bomb drops.
   some orange bombs split into 2 or 3 smaller bombs.
   a rocket explosion destroys an aircraft on contact (stops future drops).
   the custom campaign json specifies each aircraft and the bomb orders.
   none of these extra enemies appear in the supplied classic waves.

5. night post tools (custom waves only)
   forecasts: press f to see the predicted positions of bombs about 1.5
   seconds ahead. these guides are not bombs and cannot cause any damage.

   bookmarks: press b to save an aim position and tab to recall a position,
   or x to clear the positions that were saved. the limit is 3 bookmarks.

   slow field: hold space and the game slows bombs near the aim target.
   the field uses charge if active and refills after space is released.
   only bombs within 125 pixels of the aim target get the slow effect.

   ammo recycling: after every 3 bomb interceptons the game returns 1
   rocket to the silo with the least ammunition.
   a refund cannot raise the ammo of a silo above its normal limit.

6. visual effects
   rockets use the missile picture and face the direction of flight.
   rocket blasts expand over time and some interceptions draw a gold
   signal that fades toward a city that survives. split bombs leave a brief
   circle. the menus, status cards and score screens use simple animations.

gameplay rules
-----------------------
all classic waves keep the original gameplay rules and speeds.
bombs travel toward cities or silos. the player fires rockets with 1, 2,
or 3; the silos don't fire on their own. rockets explode at the aim
point. a bomb is removed if the center of the bomb enters a blast as it grows.

the player loses as soon as all 6 cities are destroyed. the player wins
if at least 1 city remains and all enemy bombs are gone. a win also
waits until all rockets and explosions on the screen have finished.

credits and files
-----------------
the original game framework, sprites, fonts, and wav sounds come from the
cs 1110 missile shield package/assignment. the plane image that faces right
is a flipped copy of the plane picture from the supplied assignment.

"""
Models module for MissileShield

This module contains the model classes for the Missile Shield game. Anything 
that you interact with on the screen is model: the silos, the cities, the 
missiles, and so on.

The classes provided in this module are sufficient for the core game. You only
need to add classes to this module if you are adding extensions to the game.
You are qlwo free to make any changes to these classes if you want. 

If you are unsure about  whether to make a new class or not, please ask on 
Ed Discussions. We will answer.

authors: joon lee (jl4875) + richard li (rl998)
date: december 6, 2026.
"""
from consts import *
from game2d import *
import math


# PRIMARY RULE: Models are not allowed to access anything in any module other 
# than consts.py. If you need extra information from a wave object, then it 
# should be a parameter in your method.
class Silo(GImage):
    """
    A class representing a silo
    
    Silos contain the ammunition for the missile shield. Every time you fire
    a defensive strike, it must consume ammo from one of your silos. One a
    silo runs out of ammo it is no longer usable this wave. Hence ammunition
    is the primary attribute this class must add to GImage.
    
    If a missile collides with a silo, it does not destroy it. However, it does
    immediately destroy all ammunition, making the silo useless.
    
    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # _ammunition: number of rockets that are left in this silo (int >= 0)
    # invariant: _ammunition is an int greater than or equal to 0
    # _ammunition_label: GLabel that shows the curent rocket count
    # invariant: _ammunition_label is a GLabel with text str(_ammunition)
    # _ammunition_badge: dark GRectangle behind the rocket count
    # _ammunition_track: GRectangle that shows the full ammo bar
    # _ammunition_fill: GRectangle that shows how much ammo is left

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    
    def getAmmo(self):
        """
        returns the number of rockets that are left in this silo (int at least
        0)
        """
        remaining_ammunition = self._ammunition
        return remaining_ammunition

    def setAmmo(self, amount):
        """
        sets the number of rockets left and updates the number on the silo

        parameter amount: how many rockets this silo should have now
        precondition: amount is an int greater than or equal to 0
        """
        assert type(amount) == int
        assert amount >= 0
        self._ammunition = amount
        number_to_display = str(amount)
        self._ammunition_label.text = number_to_display

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self, x):
        """
        creates a full silo centered at x with its bottom at screen height 0

        parameter x: where the center of the silo goes horizontally
        precondition: x is a number (int or float)
        """
        silo_center_height = SILO_HEIGHT / 2
        super().__init__(x=x, y=silo_center_height, width=SILO_WIDTH,
                         height=SILO_HEIGHT, source=SILO_IMAGE)
        self._ammunition = AMMO_COUNT
        self._make_ammo_display(x)

    # ADDITIONAL METHODS AS NEEDED
    def draw(self, view):
        """
        draws the silo image and rocket count plus the bar for ammo that is
        left

        parameter view: where to draw this silo
        precondition: view is a GView
        """
        super().draw(view)
        self._draw_ammo_display(view)

    def _make_ammo_display(self, x):
        """
        creates the rocket count label, dark background, and ammo bar
        for this silo

        parameter x: where the center of this silo goes horizontally
        precondition: x is a number (int or float)
        """
        starting_number = str(self._ammunition)
        self._ammunition_badge = GRectangle(
            x=x, y=32, width=68, height=52, fillcolor=UI_SURFACE,
            linecolor=UI_BORDER, linewidth=1)
        self._ammunition_label = GLabel(
            x=x, y=35, text=starting_number, font_name=THEME_FONT,
            font_size=32, linecolor=UI_TEXT)
        self._ammunition_track = GRectangle(
            x=x, y=12, width=48, height=3, fillcolor=UI_BORDER,
            linewidth=0)
        self._ammunition_fill = GRectangle(
            x=x, y=12, width=48, height=3, fillcolor=UI_ACCENT,
            linewidth=0)

    def _draw_ammo_display(self, view):
        """
        moves the ammo display to follow this silo and draws the
        bar for ammo that is left

        parameter view: where to draw this ammo display
        precondition: view is a GView
        """
        self._ammunition_badge.x = self.x
        self._ammunition_badge.y = self.bottom + 32
        self._ammunition_badge.draw(view)
        self._ammunition_label.x = self.x
        self._ammunition_label.y = self.bottom + 35
        self._ammunition_label.draw(view)
        self._ammunition_track.x = self.x
        self._ammunition_track.y = self.bottom + 12
        self._ammunition_track.draw(view)
        if self._ammunition > 0:
            ammo_fraction = min(self._ammunition / AMMO_COUNT, 1)
            self._ammunition_fill.width = 48 * ammo_fraction
            self._ammunition_fill.left = self.x - 24
            self._ammunition_fill.y = self.bottom + 12
            self._ammunition_fill.draw(view)


class City(GImage):
    """
    A class representing a city that gets blown up.
    
    For the most part, citiess are just drawn to the screen. There is no need 
    for a lot of custom methods in this class. Indeed, the primary reason the 
    class exists is so we keep the image source and size all in one place.
    With that said, you are unlikely to need any methods here other than the 
    initializer.
    
    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # _alive: True while the city survives, False after it is destroyed
    # invariant: _alive is a bool that stays False after destruction

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    
    def getAlive(self):
        """
        returns True while the city is alive and False after it has been
        destroyed
        """
        is_this_city_alive = self._alive
        return is_this_city_alive

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self, x):
        """
        creates a living city centered at x with its bottom at CITY_OFFSET

        parameter x: where the center of the city goes horizontally
        precondition: x is a number (int or float)
        """
        half_city_height = CITY_HEIGHT / 2
        city_center_height = CITY_OFFSET + half_city_height
        super().__init__(x=x, y=city_center_height, width=CITY_WIDTH,
                         height=CITY_HEIGHT, source=CITY_IMAGE)
        self._alive = True

    # ADDITIONAL METHODS AS NEEDED
    def destroy(self):
        """
        marks the city as destroyed so it cannot become alive again
        """
        
        self._alive = False

    def draw(self, view):
        """
        draws the city image only while the city is still alive

        parameter view: where to draw this city
        precondition: view is a GView
        """
        if self._alive:
            super().draw(view)


class Target(GImage):
    """
    A class representing the target reticule
    
    The target reticule is what you use to aim your rockets. Per the 
    instructions, it has a variable speed. When it moves, it starts at
    AIM_SPEED_STEP pixels per second, and increases until it reaches
    AIM_SPEED_LIMIT
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # _movement_speed: current aim speed in pixels per nominal frame
    # invariant: _movement_speed is a number from 0 to AIM_SPEED_LIMIT

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    
    def getSpeed(self):
        """
        returns the aim speed in pixels per nominal frame (at 60 fps)
        """
        speed_right_now = self._movement_speed
        return speed_right_now

    def setSpeed(self, speed):
        """
        sets the aim speed between 0 and AIM_SPEED_LIMIT, inclusive

        parameter speed: movement speed in pixels per nominal frame
        precondition: speed is a number from 0 through AIM_SPEED_LIMIT
        """
        assert type(speed) == int or type(speed) == float
        assert speed >= 0
        assert speed <= AIM_SPEED_LIMIT
        self._movement_speed = speed

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self, x, y):
        """
        creates the marker for aim at (x, y) with movement speed 0

        parameter x: where the center of the reticule goes horizontally
        precondition: x is a number (int or float)
        parameter y: where the center of the reticule goes vertically
        precondition: y is a number (int or float)
        """
        super().__init__(x=x, y=y, width=AIM_WIDTH, height=AIM_HEIGHT,
                         source=AIM_IMAGE)
        self._movement_speed = 0
        

    # ADDITIONAL METHODS AS NEEDED
class Bomb(GEllipse):
    """
    A class representing a dropping bomb
    
    Bombs are defined in the wave JSON file. Each bomb has a start time and
    it should not appear on the screen until its time has past.  A bomb drops
    until it collides with a silo or city (or where a city should be). At
    that point it is destroyed.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # _starting_x: fixed horizontal coordinate where the bomb trail starts
    # invariant: _starting_x is a number and does not change
    # _starting_y: fixed vertical coordinate where the bomb trail starts
    # invariant: _starting_y is a number and does not change
    # _destination_x: fixed horizontal coordinate of the bomb target
    # invariant: _destination_x is a number and does not change
    # _destination_y: fixed vertical coordinate of the bomb target
    # invariant: _destination_y is a number and does not change
    # _drop_time: seconds after the wave starts when this bomb appears
    # invariant: _drop_time is a number that is at least 0 and does not change
    # _target_slot: original target slot number (0 through 8)
    # invariant: _target_slot is an int from 0 through 8 and does not change
    # _arrived: True after the bomb reaches its destination
    # invariant: _arrived is a bool; True means the bomb reached its target
    # _tail: a line from the bomb start to the current position of the bomb
    # invariant: _tail is a GPath with 4 coordinates and BOMB_TAIL color

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    
    def getStartTime(self):
        """
        returns the scheduled drop time in seconds after the wave begins
        """
        time_when_it_drops = self._drop_time
        return time_when_it_drops

    def getTargetSlot(self):
        """
        returns the original target slot number (an int from 0 to 8)
        """
        slot_that_gets_hit = self._target_slot
        return slot_that_gets_hit

    def getArrived(self):
        """
        returns True after the bomb reaches its fixed destination
        """
        did_the_bomb_arrive = self._arrived
        return did_the_bomb_arrive

    def getRemainingTime(self, speed):
        """
        estimates seconds until the bomb reaches the destination at this speed

        this assumes the speed of the bomb stays the same. if the speed
        changes later, the actual arrival time will be different
        parameter speed: assumed speed of the bomb in pixels per second
        precondition: speed is a number greater than 0
        """
        remaining_distance = self._distance_to_destination()
        remaining_seconds = remaining_distance / speed
        return remaining_seconds

    def getFuturePosition(self, seconds, speed):
        """
        returns the predicted (x, y) position after the bomb moves for the
        number of seconds at the supplied speed

        the position stops at the target and does not pass the target.
        the prediction assumes a constant speed, so it may change if the
        slow field changes the speed of the bomb
        parameter seconds: how many seconds into the future to predict
        precondition: seconds is a number that is at least 0
        parameter speed: assumed speed of the bomb in pixels per second
        precondition: speed is a number that is at least 0
        """
        horizontal_difference = self._destination_x - self.x
        vertical_difference = self._destination_y - self.y
        remaining_distance = self._distance_to_destination()
        requested_distance = seconds * speed
        if remaining_distance == 0:
            future_place = (self._destination_x, self._destination_y)
            return future_place
        elif requested_distance >= remaining_distance:
            return (self._destination_x, self._destination_y)
        else:
            horizontal_direction = horizontal_difference / remaining_distance
            vertical_direction = vertical_difference / remaining_distance
            horizontal_movement = horizontal_direction * requested_distance
            vertical_movement = vertical_direction * requested_distance
            future_x = self.x + horizontal_movement
            future_y = self.y + vertical_movement
            return (future_x, future_y)

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self, start_x, start_y, target_x, target_y,
                 drop_time, target_slot):
        """
        creates a bomb at the initial position with 1 fixed destination

        parameter start_x: where the bomb starts horizontally
        precondition: start_x is a number (int or float)
        parameter start_y: where the bomb starts vertically
        precondition: start_y is a number (int or float)
        parameter target_x: the horizontal destination that stays fixed
        precondition: target_x is a number (int or float)
        parameter target_y: the vertical destination that stays fixed
        precondition: target_y is a number (int or float)
        parameter drop_time: seconds after the wave starts before the drop
        precondition: drop_time is a number that is at least 0
        parameter target_slot: original slot number of the target
        precondition: target_slot is an int from 0 through 8
        """
        bomb_diameter = 2 * BOMB_RADIUS
        super().__init__(x=start_x, y=start_y, width=bomb_diameter,
                         height=bomb_diameter, fillcolor=BOMB_COLOR)
        self._starting_x = start_x
        self._starting_y = start_y
        self._destination_x = target_x
        self._destination_y = target_y
        self._drop_time = drop_time
        self._target_slot = target_slot
        self._arrived = False
        initial_tail_points = [start_x, start_y, start_x, start_y]
        self._tail = GPath(points=initial_tail_points,
                           linewidth=BOMB_RADIUS, linecolor=BOMB_TAIL)
    # ADDITIONAL METHODS AS NEEDED

    def update(self, dt, speed):
        """
        moves the bomb toward the target at the given speed but does not
        go past the destinaion

        the controller calls this after the scheduled drop time has passed.
        after the bomb arrives, the bomb waits until the controller removes it
        parameter dt: seconds of movement to simulate
        precondition: dt is a number that is at least 0
        parameter speed: movement speed in pixels per second
        precondition: speed is a number that is at least 0
        """
        if self._arrived:
            return
        next_position = self.getFuturePosition(dt, speed)
        self.x = next_position[0]
        self.y = next_position[1]
        if self.x == self._destination_x:
            if self.y == self._destination_y:
                self._arrived = True
        new_tail_points = [self._starting_x, self._starting_y, self.x, self.y]
        self._tail.points = new_tail_points

    def draw(self, view):
        """
        draws the trail from the point at the start to the current position,
        followed by the bomb itself

        parameter view: where to draw this bomb
        precondition: view is a GView
        """
        self._tail.draw(view)
        super().draw(view)

    def _distance_to_destination(self):
        """
        returns the straight-line distance from the bomb to the destination
        """
        horizontal_difference = self._destination_x - self.x
        vertical_difference = self._destination_y - self.y
        horizontal_distance_squared = horizontal_difference ** 2
        vertical_distance_squared = vertical_difference ** 2
        total_distance_squared = horizontal_distance_squared
        total_distance_squared = (total_distance_squared +
                                  vertical_distance_squared)
        remaining_distance = total_distance_squared ** 0.5
        return remaining_distance


class Rocket(GEllipse):
    """
    A class representing a defensive rocket
    
    Unlike bombs, rockets are created by player input. The player presses a
    key to fire at the target. The trajectory of the rocket should be from
    the top center of the appropriate silo to current position of the Target
    object. When the rocket reaches that position it explodes.
    
    Rocket explosions are not instantaneous. The rocket ellipse will grow
    slowly until it reaches ROCKET_MAX_RADIUS, at which point it is removed.
    Any Bomb object that comes in contact with that explosion is destroyed.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # _starting_x: horizontal coordinate where the rocket launched
    # invariant: _starting_x is a number and does not change
    # _starting_y: vertical coordinate where the rocket launched
    # invariant: _starting_y is a number and does not change
    # _destination_x: horizontal aim position saved at launch
    # invariant: _destination_x is a number and does not change
    # _destination_y: vertical aim position saved at launch
    # invariant: _destination_y is a number and does not change
    # _exploding: True after the rocket reaches the aim point of the rocket
    # invariant: _exploding is a bool; True means the blast has started
    # _tail: line from the launch point to the rocket position
    # invariant: _tail is a GPath drawn only before the rocket explodes
    # _missile_image: GImage of the rocket sprite that appears in flight
    # the sprite points toward the aim position that was saved during flight
    # invariant: _missile_image follows the rocket until it explodes
    # invariant: width equals height and blast radius never exceeds the max
    

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    
    def getExploding(self):
        """
        returns True after this rocket reaches the aim point of the rocket
        """
        did_it_explode = self._exploding
        return did_it_explode

    def getFinished(self):
        """
        returns True once the explosion reaches the maximum radius

        the controller removes it on the next update so the largest blast
        still appears on the screen for 1 frame
        """
        current_radius = self.width / 2
        if self._exploding:
            if current_radius >= ROCKET_MAX_RADIUS:
                return True
        return False

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self, start_x, start_y, target_x, target_y):
        """
        creates a rocket from the silo that flies to the aim point

        parameter start_x: horizontal launch point at the top of the silo
        precondition: start_x is a number (int or float)
        parameter start_y: vertical launch point at the top of the silo
        precondition: start_y is a number (int or float)
        parameter target_x: the horizontal aim position copied at launch
        precondition: target_x is a number (int or float)
        parameter target_y: the vertical aim position copied at launch
        precondition: target_y is a number (int or float)
        """
        rocket_diameter = 2 * ROCKET_MIN_RADIUS
        super().__init__(x=start_x, y=start_y, width=rocket_diameter,
                         height=rocket_diameter, fillcolor=ROCKET_COLOR)
        self._starting_x = start_x
        self._starting_y = start_y
        self._destination_x = target_x
        self._destination_y = target_y
        self._exploding = False
        initial_tail_points = [start_x, start_y, start_x, start_y]
        self._tail = GPath(points=initial_tail_points,
                           linewidth=ROCKET_MIN_RADIUS,
                           linecolor=ROCKET_TAIL)
        self._missile_image = GImage(x=start_x, y=start_y,
                                      width=13, height=28,
                                      source='missile@2x.png')
        dx = target_x - start_x
        dy = target_y - start_y
        degrees = math.degrees(math.atan2(dy, dx))
        self._missile_image.angle = degrees - 90

    # ADDITIONAL METHODS AS NEEDED
    def update(self, dt):
        """
        moves the rocket toward the fixed aim point or makes the blast grow

        if the rocket arrives during this step, the time left in the step makes
        the blast grow. the rocket cannot pass its aim point and the blast
        radius cannot grow beyond ROCKET_MAX_RADIUS
        parameter dt: how many seconds to move or grow this rocket
        precondition: dt is a number that is at least 0
        """
        if self._exploding:
            self._grow_explosion(dt)
        else:
            self._move_toward_destination(dt)

    def draw(self, view):
        """
        draws the missile sprite and tail during flight, or the blast after

        parameter view: where to draw this rocket
        precondition: view is a GView
        """
        if not self._exploding:
            self._tail.draw(view)
            self._missile_image.x = self.x
            self._missile_image.y = self.y
            self._missile_image.draw(view)
        super().draw(view)

    def _move_toward_destination(self, dt):
        """
        moves the rocket to the aim point and starts the blast on arrival

        parameter dt: seconds to move the rocket
        precondition: dt is at least 0 and the rocket is not yet exploding
        """
        horizontal_difference = self._destination_x - self.x
        vertical_difference = self._destination_y - self.y
        remaining_distance = self._distance_to_destination()
        requested_distance = ROCKET_SPEED * dt
        if requested_distance >= remaining_distance:
            seconds_until_arrival = remaining_distance / ROCKET_SPEED
            seconds_left_to_grow = dt - seconds_until_arrival
            self._start_explosion(seconds_left_to_grow)
        else:
            horizontal_direction = horizontal_difference / remaining_distance
            vertical_direction = vertical_difference / remaining_distance
            horizontal_movement = horizontal_direction * requested_distance
            vertical_movement = vertical_direction * requested_distance
            self.x = self.x + horizontal_movement
            self.y = self.y + vertical_movement
            tail_points = [self._starting_x, self._starting_y, self.x, self.y]
            self._tail.points = tail_points

    def _start_explosion(self, remaining_seconds):
        """
        moves the rocket to the aim point and starts the explosion so it grows

        parameter remaining_seconds: seconds left in this step after arrival
        precondition: remaining_seconds is a number that is at least 0
        """
        
        self.x = self._destination_x
        self.y = self._destination_y
        self._exploding = True
        self.fillcolor = ROCKET_TAIL
        self._grow_explosion(remaining_seconds)

    def _grow_explosion(self, dt):
        """
        increases blast radius by ROCKET_STEP_RADIUS times dt, up to the max

        parameter dt: how many seconds this blast gets to grow
        precondition: dt is a number >= 0 and this rocket is in an explosion
        """
        old_radius = self.width / 2
        added_radius = ROCKET_STEP_RADIUS * dt
        new_radius = old_radius + added_radius
        if new_radius > ROCKET_MAX_RADIUS:
            new_radius = ROCKET_MAX_RADIUS
        new_diameter = new_radius * 2
        self.width = new_diameter
        self.height = new_diameter

    def _distance_to_destination(self):
        """
        returns the straight-line distance from the curent rocket position
        to the aim point
        """
        horizontal_difference = self._destination_x - self.x
        vertical_difference = self._destination_y - self.y
        horizontal_distance_squared = horizontal_difference ** 2
        vertical_distance_squared = vertical_difference ** 2
        total_distance_squared = horizontal_distance_squared
        total_distance_squared = (total_distance_squared +
                                  vertical_distance_squared)
        remaining_distance = total_distance_squared ** 0.5
        return remaining_distance


class SoundEffects(object):
    """
    a bank of game sounds, which is kept separate from the game rules

    each cue gets 3 voices, so quick launches overlap. stop a voice
    before it plays again because game2d cannot restart a Sound that is active
    all these wav files come from the approved assignment package. if a file
    or audio device fails, skip that cue so the game keeps going
    """
    # _sounds: dictionary of cue names and lists of 3 Sound objects
    # _next_voice: next voice index for each cue (0 through 2)
    # _enabled: bool; False mutes and stops sounds that currently play

    def getEnabled(self):
        """
        returns True if the sound bank is unmuted
        """
        do_we_play_audio = self._enabled
        return do_we_play_audio

    def getAvailable(self):
        """
        returns True if at least 1 sound cue was loaded correctly
        """
        do_any_sounds_work = len(self._sounds) > 0
        return do_any_sounds_work

    def setEnabled(self, enabled):
        """
        turns future sounds on or off and stops sounds if sound is muted

        parameter enabled: True to allow sound, False to mute
        precondition: enabled is a bool
        """
        assert type(enabled) == bool
        self._enabled = enabled
        if not enabled:
            self.stop()

    def __init__(self):
        """
        loads 3 Sound objects for each wav cue but does not play them
        """
        self._sounds = {}
        self._next_voice = {}
        self._enabled = True
        self._load_cue('start', 'air-raid.wav', 0.18)
        self._load_cue('launch', 'blast3.wav', 0.20)
        self._load_cue('explode', 'blast1.wav', 0.32)
        self._load_cue('intercept', 'ping.wav', 0.15)
        self._load_cue('impact', 'blast2.wav', 0.42)
        self._load_cue('empty', 'sizzle.wav', 0.18)
        self._load_cue('reward', 'ping.wav', 0.40)
        self._load_cue('drone', 'drone.wav', 0.16)
        self._load_cue('satellite', 'satellite.wav', 0.16)
        self._load_cue('plane', 'afterburner.wav', 0.16)
        self._load_cue('score_rocket', 'ping.wav', 0.11)
        self._load_cue('score_city', 'blast1.wav', 0.15)

    def play(self, cue):
        """
        plays the next Sound object for the requested sound cue

        3 copies let the same sound overlap. if 1 cue fails,
        disable it so other sounds and gameplay continue
        parameter cue: name of the sound effect, like 'launch' or 'impact'
        precondition: cue is a string; unknown names do nothing
        """
        if not self._enabled or cue not in self._sounds:
            return
        voices = self._sounds[cue]
        voice_number = self._next_voice[cue]
        current_sound = voices[voice_number]
        try:
            current_sound.stop()
            current_sound.play()
        except Exception as problem:
            self._disable_cue(cue, problem)
            return
        self._next_voice[cue] = (voice_number + 1) % len(voices)

    def stop(self):
        """
        stops all sound cues that are active
        """
        cue_names = list(self._sounds)
        for cue in cue_names:
            try:
                for current_sound in self._sounds[cue]:
                    current_sound.stop()
            except Exception as problem:
                self._disable_cue(cue, problem)

    def _load_cue(self, cue, filename, volume):
        """
        loads 3 copies of 1 wav file and stores them under the
        sound cue name

        parameter cue: name that play uses to find this sound
        precondition: cue is a nonempty string not already in _sounds
        parameter filename: wav filename from the Sounds folder
        precondition: filename is a nonempty string naming a sound asset
        parameter volume: volume from 0 (silent) through 1 (full)
        precondition: volume is a number from 0 through 1
        """
        voices = []
        try:
            for voice_number in range(3):
                current_sound = Sound(filename)
                current_sound.volume = volume
                voices.append(current_sound)
        except Exception as problem:
            self._report_audio_problem(cue, problem)
            return
        self._sounds[cue] = voices
        self._next_voice[cue] = 0

    def _disable_cue(self, cue, problem):
        """
        removes a broken sound cue and prints the reason it failed

        parameter cue: the sound event that failed
        precondition: cue is a key in _sounds and _next_voice
        parameter problem: the exception raised while the sound plays
        precondition: problem is an Exception
        """
        for current_sound in self._sounds[cue]:
            try:
                current_sound.stop()
            except Exception:
                pass
        del self._sounds[cue]
        del self._next_voice[cue]
        self._report_audio_problem(cue, problem)

    def _report_audio_problem(self, cue, problem):
        """
        prints the cue name and error that explains why audio failed

        parameter cue: the sound event that could not be used
        precondition: cue is a string
        parameter problem: the exception raised while using the sound
        precondition: problem is an Exception
        """
        print('sound unavailable: ' + cue + '. the game can still run.')
        print(str(problem))


class SplinterBomb(Bomb):
    """
    an orange bomb that falls and splits into 2 or 3 normal bombs

    it moves like a normal Bomb until it reaches the split height.
    then Wave replaces it with bombs aimed at the saved target slots.
    this model never needs to access the Wave controller directly
    """
    # _split_y: height where the parent splits (150 to below GAME_HEIGHT)
    # _child_slots: list of 2 or 3 target slots (0 through 8)
    # _split_done: bool; True after this bomb has split

    def getChildSlots(self):
        """
        returns a copy of the target slots for the children of the bomb
        """
        the_slots_to_use = self._child_slots[:]
        return the_slots_to_use

    def __init__(self, x, y, target_x, target_y, time, slot,
                 split_y, children):
        """
        creates an orange bomb that splits at split_y into normal bombs
        headed toward the target slots in children

        parameter x: horizontal position at the start of the parent bomb
        parameter y: vertical position at the start of the parent bomb
        parameter target_x: horizontal coordinate of the parent target
        parameter target_y: vertical coordinate of the parent target
        parameter time: seconds after the wave starts before the bomb drops
        parameter slot: target slot for the parent bomb (0 through 8)
        parameter split_y: vertical height where the parent bomb splits
        parameter children: 2 or 3 target slots for the new bombs
        precondition: positions are finite numbers and time is at least 0
        precondition: split_y is at least 150 and below GAME_HEIGHT
        precondition: every child slot is an int from 0 through 8
        """
        super().__init__(x, y, target_x, target_y, time, slot)
        self._split_y = split_y
        self._child_slots = children[:]
        self._split_done = False
        self.fillcolor = UI_ACCENT

    def shouldSplit(self):
        """
        returns True when the bomb reaches the split height and has not
        already split or arrived at the target of the bomb
        """
        if self._split_done:
            return False
        if self.getArrived():
            return False
        if self.y <= self._split_y:
            return True
        return False

    def markSplit(self):
        """
        marks the parent as split so it cannot split a 2nd time
        """
        self._split_done = True

# i cant take this anymore 😭

class SkyCourier(GImage):
    """
    a plane, drone, or satellite that drops bombs in custom waves only

    each aircraft appears at a scheduled time and has timed bomb drops
    planes move horizontally and face their direction of travel
    drones dive and change direction during flight
    satellites move slowly and release several bombs (if active)
    """
    # _kind: aircraft type ('plane', 'drone', or 'satellite')
    # _speed: nonzero base horizontal speed in pixels per second
    # _start: seconds after wave begins if aircraft appears (>= 0)
    # _drops: bomb orders that are not due yet, each with a time and target
    # _active: bool; False until the scheduled start time
    # _alive: bool; False after a rocket explosion hits the aircraft
    # _base_y: original vertical center of the aircraft in pixels
    # _motion: vertical direction (1 means up, -1 means down)
    # _drone_clock: seconds since the last drone direciton change
    # _drone_moves: number of drone turns so far (int >= 0)
    # _seconds_empty: seconds since no bomb orders are left
    # invariant: _kind is 'plane', 'drone', or 'satellite'
    # invariant: _speed is a nonzero number
    # invariant: _start is a number of seconds that is at least 0
    # invariant: _drops contains dictionaries with 'time' and 'target'
    # invariant: _active is a bool that stays True after activation
    # invariant: _alive is a bool that becomes False after destruction
    # invariant: _base_y is the initial vertical center in pixels
    # invariant: _motion is 1 (up) or -1 (down)
    # invariant: _drone_clock is at least 0 seconds since the last turn
    # invariant: _drone_moves is an int that is at least 0
    # invariant: _seconds_empty is at least 0 seconds without orders
    # invariant: destroyed aircraft cannot drop any more bombs

    def getAlive(self):
        """returns True while this aircraft has not been destroyed"""
        return self._alive

    def getActive(self):
        """returns True after the aircraft has become active"""
        return self._active

    def getKind(self):
        """returns the aircraft type: plane, drone, or satellite"""
        return self._kind

    def getFinished(self):
        """returns True if destroyed or active for 1.8 seconds without drops"""
        if not self._alive:
            return True
        if self._active and not self._drops and self._seconds_empty > 1.8:
            return True
        return False

    def __init__(self, info):
        """creates 1 aircraft sprite from custom wave data that passed checks

        parameter info: dictionary with kind, x, y, speed, start, drops
        precondition: Wave has already validated the dictionary
        """
        self._kind = info['kind']
        images = {'plane': ('plane@2x.png', 106, 40),
                  'drone': ('drone@2x.png', 68, 68),
                  'satellite': ('satellite@2x.png', 94, 54)}
        picture = images[self._kind]
        picture_file = picture[0]
        if self._kind == 'plane' and info['speed'] > 0:
            # why is this plane backwards again 😭
            picture_file = 'plane-right@2x.png'
        super().__init__(x=info['x'], y=info['y'], source=picture_file,
                         width=picture[1], height=picture[2])
        self._speed = info['speed']
        self._start = info['start']
        self._drops = list(info['drops'])
        self._active = False
        self._alive = True
        self._base_y = info['y']
        self._motion = -1
        self._drone_clock = 0
        self._drone_moves = 0
        self._seconds_empty = 0

    def update(self, dt, elapsed):
        """moves an active aircraft after the scheduled start time

        parameter dt: seconds that are at least 0 to advance this aircraft
        parameter elapsed: seconds that are at least 0 since this wave started
        """
        if not self._alive or elapsed < self._start:
            return
        self._active = True
        if self._kind == 'satellite':
            self._hover_satellite(dt)
        else:
            self.x = self.x + self._speed * dt
        if self._kind == 'drone':
            self._move_drone(dt)
        if not self._drops:
            self._seconds_empty = self._seconds_empty + dt

    def _move_drone(self, dt):
        """makes the drone dive and reverse direction about every 0.90 seconds

        parameter dt: seconds of movement in this step (at least 0)
        the drone climbs after a fall of 170 pixels below the start position
        """
        self._drone_clock = self._drone_clock + dt
        if self._drone_clock >= 0.90:
            # ugh the drone keeps changing its mind 😭
            self._drone_clock = 0
            self._motion = -self._motion
            self._drone_moves = self._drone_moves + 1
        dive_speed = 110
        if self._drone_moves % 3 == 0:
            dive_speed = 210
        self.y = self.y + dive_speed * self._motion * dt
        self.x = self.x + 68 * self._motion * dt
        if self.y < self._base_y - 170:
            self._motion = 1
        if self.y > self._base_y + 45:
            self._motion = -1

    def _hover_satellite(self, dt):
        """moves the satellite slowly sideways and slightly up or down

        parameter dt: seconds of movement in this step (at least 0)
        """
        self.x = self.x + self._speed * dt * 0.30
        self.y = self.y + self._motion * 9 * dt
        if self.y < self._base_y - 9:
            self._motion = 1
        if self.y > self._base_y + 9:
            self._motion = -1

    def takeDueDrops(self, elapsed):
        """returns bomb orders scheduled to drop by the current wave time

        each returned order is removed so it cannot drop a 2nd time
        parameter elapsed: seconds since this wave started (at least 0)
        precondition: elapsed is a number that is at least 0
        """
        ready = []
        if not self._active or not self._alive:
            return ready
        position = 0
        while position < len(self._drops):
            if self._drops[position]['time'] <= elapsed + 0.000000001:
                ready.append(self._drops[position])
                del self._drops[position]
            else:
                position = position + 1
        return ready

    def destroy(self):
        """marks the aircraft as destroyed and cancels its remaining drops"""
        self._alive = False
        self._drops = []

    def draw(self, view):
        """draws the sprite only while the aircraft is active and alive"""
        if self._active and self._alive:
            super().draw(view)

# i cant believe the planes finally face the right way 😭
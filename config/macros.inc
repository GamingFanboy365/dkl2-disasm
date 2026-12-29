; Macros for the script formats that tools/disasm.py decodes (docs/animation.md).
; Copied next to the generated source. Pointers in scripts are big endian.

; ---- Animation scripts: commands of both interpreters ----
; Player: UpdatePlayerAnim (00:1294). Objects: UpdateObjectAnim (00:1a60).

; Conditions for anim_jump_if. Any other value always jumps.
DEF ANIM_IF_AIRBORNE EQU 0 ; player: not on the ground
DEF ANIM_IF_B_HELD   EQU 1 ; player: B is held
DEF ANIM_IF_TIMER_0  EQU 2 ; object: the slot timer has run out
DEF ANIM_IF_TIMER    EQU 3 ; object: the slot timer is still running

MACRO anim_frame ; frame 0-31, steps 3-6: show a frame
	ASSERT (\1) >= 0 && (\1) < 32 && (\2) >= 3 && (\2) <= 6
	db ((\1) << 2) | ((\2) - 3)
ENDM

MACRO anim_jump ; label
	db $80, HIGH(\1), LOW(\1)
ENDM

MACRO anim_set ; metasprite set, also the hit box
	db $81, \1
ENDM

MACRO anim_target_speed ; x (forward is positive), y (down is positive), in 1/16 pixels per frame
	db $82, \1, \2
ENDM

MACRO anim_loop ; label: decrease the loop counter and jump while it is not 0
	db $83, HIGH(\1), LOW(\1)
ENDM

MACRO anim_loop_count ; n: set the loop counter
	db $84, \1
ENDM

MACRO anim_state ; n: write the state byte. The player's script also stops here
	db $85, \1
ENDM

MACRO anim_turn ; turn round
	db $90
ENDM

MACRO anim_speed_x ; x: speed and target speed
	db $91, \1
ENDM

MACRO anim_jump_if ; condition, label
	db $93, \1, HIGH(\2), LOW(\2)
ENDM

MACRO anim_stop ; keep the last frame
	db $95
ENDM

MACRO anim_speed_y ; y: speed (objects: and target speed)
	db $97, \1
ENDM

MACRO anim_wait ; n: player: n steps. Objects: only (n & 3) + 3 steps
	db $9c, \1
ENDM

MACRO anim_ignored ; byte: a command without a handler, skipped as a single byte
	db \1
ENDM

; ---- Player only ----

MACRO anim_flag_stop ; set bit 0 of wPlayerFlags2 and stop
	db $86
ENDM

MACRO anim_wait_ground ; n: wait here until the ground is less than n pixels away
	db $87, \1
ENDM

MACRO anim_target_y ; y
	db $88, \1
ENDM

MACRO anim_target_x ; x
	db $89, \1
ENDM

MACRO anim_land_state ; n, state: enter the state when falling and closer than n pixels to the ground
	db $92, \1, \2
ENDM

MACRO anim_wait_jump ; n: wait n steps if A has been held for 5 frames
	db $94, \1
ENDM

MACRO anim_stop2 ; same as anim_stop
	db $96
ENDM

MACRO anim_show ; n: hide (0) or show (else) the player and stop
	db $9b, \1
ENDM

MACRO anim_jump_hold ; n: frames in which holding A keeps the jump going
	db $9d, \1
ENDM

; ---- Objects only ----

MACRO anim_remove ; free the slot. The interpreter still reads on to the next frame or stop
	db $96
ENDM

MACRO anim_timer ; n: set the slot timer, which drops by one every second frame
	db $98, \1
ENDM

MACRO anim_unless_timer ; skip the next byte while the slot timer runs
	db $99
ENDM

MACRO anim_extra_life
	db $9a
ENDM

MACRO anim_no_terrain ; turn terrain collision off
	db $9e
ENDM

MACRO anim_sound ; channel 0-3, sound effect
	db $9f, \1, \2
ENDM

; ---- Bosses (bank 05) ----

MACRO boss_step ; state, parameter
	db \1, \2
ENDM

MACRO boss_branch ; state, label: the parameter is a distance in steps, counted from the next step.
	; The state decides whether to go there or to continue with the next step
	db \1, LOW(((\2) - @ - 1) / 2) ; @ is already past the state byte
ENDM

MACRO path_point ; x, y in tiles of 8 pixels
	db \1, \2
ENDM

MACRO path_end
	db $ff
ENDM

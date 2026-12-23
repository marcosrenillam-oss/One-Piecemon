@ ONE PIECE: guiones de animación propios.
@ Generado por op_tools/combate/anims.py. No editar a mano.

gBattleAnimMove_OP_PistolaGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 0, 0, 7, 6, 0, 0
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	delay 7
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_GloboGoma::
	playsewithpan SE_BALLOON_RED, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -6, -4, 14, ANIM_ATTACKER, 0
	delay 12
	playsewithpan SE_BALLOON_RED, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MetralletaGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 3, 0, 1, 26, 0, 0
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 3, 1, 1, 26, 0, 0
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 11
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 2, -9, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=2, y=-9, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -15, -14, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-15, y=-14, relative_to=ANIM_TARGET, animation=1
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 5, -15, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=5, y=-15, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -16, -13, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-16, y=-13, relative_to=ANIM_TARGET, animation=2
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 8, -14, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=8, y=-14, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -13, 9, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-13, y=9, relative_to=ANIM_TARGET, animation=1
	delay 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 18, -11, 4, 3
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=18, y=-11, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	delay 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LatigoGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPieSpriteTemplate, ANIM_TARGET, 3, 1, 0, 8, 10, 0, 6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	delay 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=10, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	delay 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=12, y=0, relative_to=ANIM_TARGET, animation=2
	waitforvisualfinish
	end

gBattleAnimMove_OP_BazookaGoma::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 8, 1
	delay 10
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 0, 9, 10, -2, -8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 1, 9, 10, -2, 8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 15, 16
	delay 9
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HachaGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPieSpriteTemplate, ANIM_TARGET, 3, 2, 0, 10, 10, 0, -6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	delay 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 4, 10, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-6, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 5, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_CampanaGoma::
	playsewithpan SE_M_HEADBUTT, SOUND_PAN_ATTACKER
	createsprite gOPCabezaSpriteTemplate, ANIM_TARGET, 3, 4, 0, 8, 6, 0, 0
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	delay 16
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_CanonGoma::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 10, 1
	delay 10
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 0, 0, 8, 10, -4, -6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 0, 1, 8, 10, -4, 6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 15, 16
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, -16, -6, 8, 0
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, 6, ANIM_TARGET, -16, 6, 8, 0
	delay 8
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_StampGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPieSpriteTemplate, ANIM_TARGET, 3, 0, 0, 7, 8, 0, 4
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	delay 7
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 16, ANIM_TARGET, 0, 16, 1, 14
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 3, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HammerGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 2, 0, 10, 10, -4, -6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 2, 1, 10, 10, 4, -6
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 11
	delay 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 4, 10, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-6, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 6, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_RocketGoma::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 0, 0, 8, 6, 0, -8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPunoSpriteTemplate, ANIM_TARGET, 3, 0, 1, 8, 6, 0, 8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 11
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 11
	delay 8
	playsewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_WindUpLunge, 5, ANIM_ATTACKER, -12, 4, 10, 10, 12, 6
	createsprite gOPHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -16, 14, ANIM_ATTACKER, -16, 14, 1, 14
	delay 18
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_JetPistol::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -2, ANIM_TARGET, -18, 0, 4, 2
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -2, ANIM_TARGET, -4, 0, 4, 4
	delay 4
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_JetGatling::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -29, 7, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -15, 7, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-15, y=7, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -18, -16, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -4, -16, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-4, y=-16, relative_to=ANIM_TARGET, animation=1
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -14, 8, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 0, 8, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=8, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 2, -11, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 16, -11, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=16, y=-11, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 3, -7, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 17, -7, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=17, y=-7, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 4, -6, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 18, -6, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=18, y=-6, relative_to=ANIM_TARGET, animation=2
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -26, -14, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -12, -14, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-12, y=-14, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 2, 1
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -19, 13, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -5, 13, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-5, y=13, relative_to=ANIM_TARGET, animation=2
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, -12, 11, 3, 1
	createsprite gOPPunoLinealSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 12, -4, ANIM_TARGET, 2, 11, 3, 2
	delay 2
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=2, y=11, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	waitforvisualfinish
	end

gBattleAnimMove_OP_JetCannon::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	delay 6
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -4, ANIM_TARGET, -6, 0, 6, 4
	delay 6
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_GigantPistol::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	delay 4
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPGiganteSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 0, ANIM_TARGET, -18, 0, 10, 8
	delay 10
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 4, 0, ANIM_TARGET, 4, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=4, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_GigantStamp::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPGiganteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -4, -64, ANIM_TARGET, -4, -4, 10, 8
	delay 10
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 6, 14, 1
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -14, 16, ANIM_TARGET, -14, 16, 1, 16
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 14, 16, ANIM_TARGET, 14, 16, 1, 16
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 8, 14, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_KingKongGun::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 8, 0, ANIM_ATTACKER, 8, 0, 1, 16
	delay 12
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPHakiSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -6, ANIM_TARGET, -6, -4, 12, 10
	delay 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 18, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, 0, ANIM_TARGET, -6, 0, 1, 10
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, -10, ANIM_TARGET, 8, -10, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 18, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_DawnRocket::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 20
	delay 8
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 4, -10, ANIM_TARGET, -20, -10, 7, 2
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 4, 0, ANIM_TARGET, -20, 0, 7, 2
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 4, 10, ANIM_TARGET, -20, 10, 7, 2
	createsprite gOPEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 8, 0, ANIM_TARGET, -6, 0, 8, 6
	delay 8
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_JetBazooka::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -8, ANIM_TARGET, -20, -8, 5, 2
	createsprite gOPFuegoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 8, ANIM_TARGET, -20, 8, 5, 2
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 0, 5, 8, -2, -8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 1, 5, 8, -2, 8
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 15, 16
	delay 6
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 10, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_GigantAxe::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 10, ANIM_ATTACKER, 0, 10, 1, 14
	delay 6
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPGiganteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -30, -72, ANIM_TARGET, -2, -6, 9, 8
	delay 9
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 7, 16, 1
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -16, 16, ANIM_TARGET, -16, 16, 1, 16
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 16, 16, ANIM_TARGET, 16, 16, 1, 16
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 9, 14, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ElephantGun::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(6, 0, 2)
	createsprite gOPAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 12, 0, ANIM_ATTACKER, 12, 0, 1, 14
	delay 12
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPHakiSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -24, ANIM_TARGET, -4, -2, 11, 10
	delay 11
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 7, 0, 16, 1
	createsprite gOPRocasSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 18, ANIM_TARGET, 0, 18, 1, 14
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -4, 0, ANIM_TARGET, -4, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 11, 0, 16, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(6, 0, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LeoBazooka::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(20, 0, 4)
	createsprite gOPAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -20, 4, ANIM_ATTACKER, -20, 4, 1, 16
	createsprite gOPAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 20, 4, ANIM_ATTACKER, 20, 4, 1, 16
	delay 10
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 0, 7, 10, -4, -10
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 0, 15, 16
	createsprite gOPPalmaSpriteTemplate, ANIM_TARGET, 3, 0, 1, 7, 10, -4, 10
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 1, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 2, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 3, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 4, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 5, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 6, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 7, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 8, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 9, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 10, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 11, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 12, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 13, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 14, 16
	createsprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, 1, 15, 16
	delay 7
	createsprite gOPAuraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 14, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 10
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 8, ANIM_TARGET, 0, 8, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(20, 0, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BajrangGun::
	playsewithpan SE_M_DRAGON_RAGE, SOUND_PAN_ATTACKER
	createsprite gOPHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -30, -10, ANIM_ATTACKER, -30, -10, 1, 24
	createsprite gOPHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 30, -10, ANIM_ATTACKER, 30, -10, 1, 24
	delay 14
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPHakiSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -16, ANIM_TARGET, -4, -4, 14, 12
	delay 6
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 16, 0, RGB_WHITE
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 4, 24, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, -8, ANIM_TARGET, -8, -8, 1, 12
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 6, ANIM_TARGET, 8, 6, 1, 12
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -16, ANIM_TARGET, 0, -16, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 14, 0, 22, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Constriccion::
	playsewithpan SE_M_BIND, SOUND_PAN_TARGET
	createsprite gOPAnilloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -46, ANIM_TARGET, 0, -16, 8, 30
	delay 6
	createsprite gOPAnilloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -32, ANIM_TARGET, 0, -2, 8, 24
	delay 6
	createsprite gOPAnilloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -18, ANIM_TARGET, 0, 12, 8, 18
	delay 6
	createvisualtask AnimTask_ScaleMonAndRestore, 5, 4, -2, 8, ANIM_TARGET, 0
	playsewithpan SE_M_BIND, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 8, 2
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mordisco::
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPMandibulaArribaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -42, ANIM_TARGET, 0, -10, 8, 8
	createsprite gOPMandibulaAbajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 42, ANIM_TARGET, 0, 10, 8, 8
	delay 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Culatazo::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gOPFusilSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 14, 0, ANIM_TARGET, -4, 0, 7, 6
	delay 7
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-4, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Disparo::
	createsprite gOPFusilSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, 2, ANIM_ATTACKER, 14, 2, 1, 16
	delay 4
	playsewithpan SE_BANG, SOUND_PAN_ATTACKER
	createsprite gOPFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 30, -6, ANIM_ATTACKER, 30, -6, 1, 6
	createsprite gOPBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 30, -6, ANIM_TARGET, 0, 0, 6, 0
	delay 6
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 5, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Firmes::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createsprite gOPInsigniaSpriteTemplate, ANIM_ATTACKER, 0, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -34, 12, 20
	createvisualtask AnimTask_ScaleMonAndRestore, 5, 0, -3, 8, ANIM_ATTACKER, 0
	blend_color_cycle selector=F_PAL_ATTACKER, delay=2, num_blends=2, initial_blend_y=0, target_blend_y=10, color=RGB(31, 26, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Navajazo::
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createsprite gOPNavajaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -20, -20, ANIM_TARGET, 16, 16, 8, 2
	delay 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Robo::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gOPNavajaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 14, 0, ANIM_TARGET, 0, 0, 7, 2
	delay 7
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 6
	playsewithpan SE_M_PAY_DAY, SOUND_PAN_TARGET
	createsprite gOPSacoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_ATTACKER, 0, -6, 14, 6
	waitforvisualfinish
	end

gBattleAnimMove_OP_Botellazo::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gOPBotellaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, -16, ANIM_TARGET, 0, -12, 10, 2
	delay 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-12, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_GLASS_FLUTE, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	waitforvisualfinish
	end

gBattleAnimMove_OP_TragoRon::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPBotellaSpriteTemplate, ANIM_ATTACKER, 0, ANIM_ATTACKER, 14, -4, ANIM_ATTACKER, 4, -20, 12, 24
	delay 14
	playsewithpan SE_M_SWAGGER2, SOUND_PAN_ATTACKER
	blend_color_cycle selector=F_PAL_ATTACKER, delay=2, num_blends=3, initial_blend_y=0, target_blend_y=10, color=RGB(31, 4, 4)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Periodicazo::
	playsewithpan SE_M_WING_ATTACK, SOUND_PAN_ATTACKER
	createsprite gOPPeriodicoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -8, ANIM_TARGET, 0, -4, 9, 4
	delay 9
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-4, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Corte::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 4, 6
	delay 3
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=4, y=0, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Tajo::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 5, 5
	delay 2
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -14, -14, ANIM_TARGET, 10, 10, 5, 6
	delay 4
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 14, -12, ANIM_TARGET, -10, 10, 5, 6
	delay 3
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Espadazo::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 8
	delay 4
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -24, ANIM_TARGET, 0, 4, 6, 6
	delay 6
	createsprite gOPShChoqueSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Desarme::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 3, 5
	delay 3
	createsprite gOPShChoqueSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -6, ANIM_TARGET, -6, -6, 1, 12
	delay 4
	createsprite gOPShDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -6, ANIM_TARGET, 20, -30, 10, 0
	playsewithpan SE_M_SKETCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Agilidad::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPShVelocidadSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, 0, ANIM_ATTACKER, -24, 0, 8, 0
	delay 4
	createsprite gOPShVelocidadSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -10, ANIM_ATTACKER, -24, -10, 8, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_GolpePreciso::
	createsprite gOPShDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	delay 6
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	createsprite gOPShRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 0, ANIM_TARGET, 0, 0, 5, 4
	delay 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Provocacion::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPShDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -30, ANIM_ATTACKER, 0, -30, 1, 14
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 14, 1
	delay 14
	playsewithpan SE_M_SWAGGER2, SOUND_PAN_TARGET
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 8, RGB(31, 6, 6)
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 8, 0, RGB(31, 6, 6)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Intimidar::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 0, 0)
	createsprite gOPShRayoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -20, ANIM_TARGET, 0, -20, 1, 16
	createsprite gOPShRayoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 16
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 16, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(4, 0, 0)
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(4, 0, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Embestida::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPShVelocidadSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -10, 0, ANIM_ATTACKER, -36, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 4
	delay 4
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Amago::
	playsewithpan SE_M_FAINT_ATTACK, SOUND_PAN_ATTACKER
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -22, ANIM_TARGET, 0, -22, 1, 5
	delay 5
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createsprite gOPShCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -16, 10, ANIM_TARGET, 12, 4, 4, 5
	delay 4
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HakiObservacion::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 4, 4)
	createsprite gOPShPulsoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 10
	delay 8
	createsprite gOPShPulsoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -18, ANIM_ATTACKER, 0, -18, 1, 10
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 4, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HakiArmadura::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 10, RGB(2, 2, 4)
	createsprite gOPShAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -14, 6, ANIM_ATTACKER, -14, 6, 1, 16
	createsprite gOPShAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, 6, ANIM_ATTACKER, 14, 6, 1, 16
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 12, 1
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 10, 0, RGB(2, 2, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_CorteRojo::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 6
	createsprite gOPShCorteRojoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 8, 4
	delay 8
	createsprite gOPShRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_TajoPresion::
	playsewithpan SE_M_RAZOR_WIND2, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 5, 6
	delay 3
	createsprite gOPShCorteRojoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	createsprite gOPShOndaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 16, ANIM_TARGET, 0, 16, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HakiEmision::
	playsewithpan SE_M_PSYBEAM, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 0, 2)
	createsprite gOPShAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -16, 4, ANIM_ATTACKER, -16, 4, 1, 18
	createsprite gOPShAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 16, 4, ANIM_ATTACKER, 16, 4, 1, 18
	createsprite gOPShRayoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -30, ANIM_ATTACKER, 0, -30, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 14, 1
	delay 20
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 0, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_RupturaInterna::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 3, 6
	delay 6
	createsprite gOPShDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 6
	delay 4
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 4, RGB(31, 0, 0)
	createsprite gOPShRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, 4, ANIM_TARGET, -6, 4, 1, 10
	createsprite gOPShChoqueSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, -6, ANIM_TARGET, 6, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 12, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(31, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_OndaHaki::
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 0, 0)
	createsprite gOPShPulsoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 10, 4
	delay 6
	createsprite gOPShPulsoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 10, 4
	delay 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_GUST, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kamusari::
	playsewithpan SE_M_THUNDERBOLT, SOUND_PAN_ATTACKER
	createsprite gOPShRayoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -26, ANIM_ATTACKER, 0, -26, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(6, 0, 0)
	delay 12
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 6
	createsprite gOPShCorteRojoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -10, ANIM_TARGET, 0, -2, 7, 4
	delay 7
	createsprite gOPShRayoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 14
	createsprite gOPShRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 2, ANIM_TARGET, 0, 2, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(6, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HakiConquistador::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(4, 0, 0)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 0, 0)
	createsprite gOPShConquistadorSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 20
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 18, 1
	delay 18
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createsprite gOPShConquistadorSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 16
	createsprite gOPShOndaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 18, ANIM_TARGET, 0, 18, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 18, 1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 0, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(4, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_RedForce::
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(4, 10, 24)
	createsprite gOPShBarcoSpriteTemplate, ANIM_TARGET, 3, ANIM_ATTACKER, -40, 6, ANIM_TARGET, 0, 4, 18, 6
	delay 16
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createsprite gOPShOndaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 16, ANIM_TARGET, 0, 16, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 12, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(4, 10, 24)
	waitforvisualfinish
	end

gBattleAnimMove_OP_FinCombate::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(2, 0, 0)
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPShAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 6, ANIM_ATTACKER, 0, 6, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 0, 0)
	delay 10
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 4
	createsprite gOPShVelocidadSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -20, 0, 5, 0
	createsprite gOPShCorteRojoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 5, 6
	delay 5
	createsprite gOPShRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createsprite gOPShConquistadorSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 0, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(2, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkDisparo::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 7, 0
	delay 7
	createsprite gOPLkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	createsprite gOPLkHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -10, ANIM_ATTACKER, 22, -10, 1, 10
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkPlacaje::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 6
	delay 5
	createsprite gOPLkOndaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, 0, ANIM_TARGET, -6, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkEmbestida::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPLkCargaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -10, 0, ANIM_ATTACKER, -40, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 4
	delay 4
	createsprite gOPLkPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkDisperso::
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 6
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, -14, -12, 7, 0
	delay 2
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 7, 0
	delay 2
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 14, 10, 7, 0
	delay 6
	createsprite gOPLkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -8, ANIM_TARGET, -10, -8, 1, 8
	createsprite gOPLkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 8, ANIM_TARGET, 10, 8, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkIntimidacion::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -3, -3, 14, ANIM_ATTACKER, 0
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(2, 2, 8)
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(2, 2, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkGolpeCuerpo::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 6, 1
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 6
	delay 6
	createsprite gOPLkDerriboSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 12
	createsprite gOPLkChoqueSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 10
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 10, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkRecuperacion::
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_ATTACKER
	createsprite gOPLkCarneSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 10, -16, ANIM_ATTACKER, 10, -16, 1, 14
	delay 10
	playsewithpan SE_M_MILK_DRINK, SOUND_PAN_ATTACKER
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -8, ANIM_ATTACKER, 0, -8, 1, 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(12, 31, 12)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(12, 31, 12)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkApoyo::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -12, -12, ANIM_ATTACKER, -12, -12, 1, 14
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 12, -6, ANIM_ATTACKER, 12, -6, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 26, 8)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 26, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkCanonazo::
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -18, 0, ANIM_TARGET, -18, 0, 1, 8
	delay 4
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	createsprite gOPLkHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -10, ANIM_ATTACKER, 22, -10, 1, 12
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkPreciso::
	createsprite gOPLkMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	delay 10
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 5
	createsprite gOPLkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkRafaga::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, -10, -4, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 4, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 10, -4, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, -10, 4, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -4, 5, 0
	delay 3
	delay 4
	createsprite gOPLkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	createsprite gOPLkHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -10, ANIM_ATTACKER, 22, -10, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkRefuerzo::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 12, 4)
	createsprite gOPLkFuegoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 10, ANIM_ATTACKER, 0, 10, 1, 14
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 12, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkComida::
	playsewithpan SE_M_MILK_DRINK, SOUND_PAN_ATTACKER
	createsprite gOPLkCarneSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -20, ANIM_ATTACKER, 4, -12, 5, 4
	delay 8
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -8, ANIM_ATTACKER, 0, -8, 1, 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 4, RGB(12, 31, 12)
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 4, 0, RGB(12, 31, 12)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkProvocacion::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 14, 1
	createsprite gOPLkCarneSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -18, ANIM_ATTACKER, 14, -18, 1, 14
	delay 14
	playsewithpan SE_M_SWAGGER2, SOUND_PAN_TARGET
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 8, RGB(31, 6, 6)
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 8, 0, RGB(31, 6, 6)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkCargado::
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 20, 4)
	delay 12
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 20, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkImplacable::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPLkDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPLkDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	delay 4
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkCobertura::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(10, 4, 0)
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -8, ANIM_TARGET, -14, -8, 7, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -2, ANIM_TARGET, 0, 0, 7, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, 4, ANIM_TARGET, 14, 8, 7, 0
	delay 3
	delay 6
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, 0, ANIM_TARGET, -12, 0, 1, 10
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 12, 4, ANIM_TARGET, 12, 4, 1, 10
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 12, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(10, 4, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkDefensa::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 28, 12)
	createsprite gOPLkOndaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 16, -4, ANIM_ATTACKER, 16, -4, 1, 14
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 28, 12)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkPrecision::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPLkMiraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 24, 4)
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 24, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkCarne::
	playsewithpan SE_M_MORNING_SUN, SOUND_PAN_ATTACKER
	createsprite gOPLkCarneSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -40, ANIM_ATTACKER, 6, -14, 10, 10
	delay 10
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0
	playsewithpan SE_M_MILK_DRINK, SOUND_PAN_ATTACKER
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -8, -10, ANIM_ATTACKER, -8, -10, 1, 14
	createsprite gOPLkCuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 8, -2, ANIM_ATTACKER, 8, -2, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(12, 31, 12)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(12, 31, 12)
	waitforvisualfinish
	end

gBattleAnimMove_OP_LkComandante::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(8, 0, 0)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createsprite gOPLkFuegoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 4, 4)
	delay 12
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -10, ANIM_TARGET, -12, -5, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -2, ANIM_TARGET, 0, 5, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, 6, ANIM_TARGET, 12, -5, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -10, ANIM_TARGET, -12, 5, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -2, ANIM_TARGET, 0, -5, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPLkEscopetaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, 6, ANIM_TARGET, 12, 5, 6, 0
	delay 3
	delay 4
	createsprite gOPLkExplosionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	createsprite gOPLkDerriboSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 4, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(8, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnDisparo::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 7, 0
	delay 7
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	createsprite gOPBnHumoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -10, ANIM_ATTACKER, 22, -10, 1, 10
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnApuntar::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPBnObservacionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 20
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 1, 0, 6, 1
	delay 16
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnRapido::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 4, 0
	delay 4
	createsprite gOPBnDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnCorteTiro::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gOPBnVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, 0, 0, 7, 4
	delay 7
	createsprite gOPBnDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnIntimidacion::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(18, 6, 28)
	createsprite gOPBnPresionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 16
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(18, 6, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnPreciso::
	createsprite gOPBnObservacionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	delay 8
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 5
	createsprite gOPBnDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnSupresion::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 12, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 6, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 3
	delay 4
	createsprite gOPLkPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnObservacion::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(6, 12, 31)
	createsprite gOPBnObservacionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -8, ANIM_ATTACKER, 0, -8, 1, 14
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(6, 12, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnDoble::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 5
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	delay 4
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 5
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnMarcado::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPBnObservacionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	delay 8
	createsprite gOPBnDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(18, 6, 28)
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(18, 6, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnCargado::
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 6, ANIM_ATTACKER, 0, 6, 1, 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(18, 6, 28)
	delay 14
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 5
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(18, 6, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnContra::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createsprite gOPBnDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 10, -10, ANIM_ATTACKER, 10, -10, 1, 8
	delay 6
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 4
	createsprite gOPBnVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 0, ANIM_TARGET, 0, 0, 4, 4
	delay 4
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnPrecision::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPBnObservacionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(6, 12, 31)
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(6, 12, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnRafagaHaki::
	playsewithpan SE_M_PSYBEAM, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(18, 6, 28)
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -14, 6, ANIM_ATTACKER, -14, 6, 1, 14
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, 6, ANIM_ATTACKER, 14, 6, 1, 14
	delay 10
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_TARGET
	createsprite gOPBnPresionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 14
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(18, 6, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnConquistador::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(4, 0, 0)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 0, 0)
	createsprite gOPBnConquistadorSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 10, 6
	delay 8
	createsprite gOPBnConquistadorSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 10, 6
	delay 10
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 14, 1
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 0, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(4, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnImplacable::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 6, 5, 0
	delay 2
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPBnDisparoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 22, -6, ANIM_ATTACKER, 22, -6, 1, 3
	createsprite gOPBnDisparoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, -6, 5, 0
	delay 2
	delay 4
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnLejano::
	createsprite gOPBnObservacionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	delay 8
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 6
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 0, 12, 0
	delay 12
	createsprite gOPBnDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnPresion::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(6, 0, 10)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(18, 6, 28)
	createsprite gOPBnPresionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 6, ANIM_TARGET, -10, 6, 1, 18
	createsprite gOPBnPresionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 6, ANIM_TARGET, 10, 6, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(18, 6, 28)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(6, 0, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnEstratega::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createsprite gOPBnObservacionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 12
	delay 8
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(18, 6, 28)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(18, 6, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnInterrupcion::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPBnDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 20, -6, ANIM_ATTACKER, 20, -6, 1, 4
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 4, 0
	delay 4
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BnDominio::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(4, 0, 8)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(18, 6, 28)
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -14, 6, ANIM_ATTACKER, -14, 6, 1, 20
	createsprite gOPBnAuraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, 6, ANIM_ATTACKER, 14, 6, 1, 20
	createsprite gOPBnObservacionSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -14, ANIM_ATTACKER, 0, -14, 1, 20
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createsprite gOPBnConquistadorSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -6, ANIM_TARGET, 0, 0, 8, 4
	createsprite gOPBnPrecisionSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 22, -6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPBnPresionSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 6, ANIM_TARGET, 0, 6, 1, 16
	createsprite gOPBnImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(18, 6, 28)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(4, 0, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaDisparo::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 0, 5, 0
	delay 5
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaPunteria::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPYaMiraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 24, 4)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 24, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaDoble::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, -6, -4, 5, 0
	delay 5
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -4, ANIM_TARGET, -6, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-6, y=-4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 6, 4, 5, 0
	delay 5
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, 4, ANIM_TARGET, 6, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=6, y=4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaPaso::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPYaOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -10, 0, ANIM_ATTACKER, -10, 0, 1, 12
	createsprite gOPYaEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 20, 0, ANIM_ATTACKER, -24, 0, 8, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 8, 1
	delay 12
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaImpacto::
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 0, 6, 0
	delay 6
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaLejano::
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -16, ANIM_ATTACKER, 0, -16, 1, 10
	delay 8
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 5
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 0, 12, 0
	delay 12
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaMira::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPYaFocoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 18
	createsprite gOPYaMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 1, 0, 8, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaRebote::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, -20, -34, 6, 0
	delay 6
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	createsprite gOPYaFocoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -20, -34, ANIM_TARGET, -20, -34, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -20, -34, ANIM_TARGET, 0, 0, 4, 0
	delay 4
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaCobertura::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(20, 16, 10)
	createsprite gOPYaOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -4, ANIM_ATTACKER, 14, -4, 1, 14
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(20, 16, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaRafaga::
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, -12, -5, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 5, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 12, -5, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, -12, 5, 5, 0
	delay 3
	playsewithpan SE_M_DOUBLE_SLAP, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, -5, 5, 0
	delay 3
	delay 4
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -6, ANIM_TARGET, -10, -6, 1, 8
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 6, ANIM_TARGET, 10, 6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaOjo::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -14, ANIM_ATTACKER, 0, -14, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 24, 4)
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 24, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaPreciso::
	createsprite gOPYaMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	delay 10
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 4
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 0, 4, 0
	delay 4
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaEsquiva::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPYaOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -4, ANIM_ATTACKER, 0, -4, 1, 14
	createsprite gOPYaEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -24, 6, ANIM_ATTACKER, 24, 6, 8, 0
	delay 4
	createsprite gOPYaEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -10, ANIM_ATTACKER, -24, -10, 8, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 4, 0, 10, 1
	delay 12
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaMarca::
	playsewithpan SE_M_LOCK_ON, SOUND_PAN_ATTACKER
	createsprite gOPYaFocoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	delay 6
	createsprite gOPYaMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(31, 6, 6)
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(31, 6, 6)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaConcentracion::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 24, 4)
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -16, ANIM_ATTACKER, 0, -16, 1, 16
	createsprite gOPYaFocoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 2, ANIM_ATTACKER, 0, 2, 1, 16
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 24, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaPercepcion::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(8, 14, 31)
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -16, ANIM_ATTACKER, 0, -16, 1, 12
	delay 10
	playsewithpan SE_M_PSYBEAM, SOUND_PAN_TARGET
	createsprite gOPYaOndasSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 10, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(8, 14, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaSalva::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(10, 6, 0)
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -10, ANIM_ATTACKER, 24, -10, 1, 3
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -10, ANIM_TARGET, -14, -6, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 3
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -6, ANIM_TARGET, 0, 6, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -2, ANIM_ATTACKER, 24, -2, 1, 3
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, -2, ANIM_TARGET, 14, -6, 6, 0
	delay 3
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, 2, ANIM_ATTACKER, 24, 2, 1, 3
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 24, 2, ANIM_TARGET, -14, 6, 6, 0
	delay 3
	delay 5
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, 0, ANIM_TARGET, -12, 0, 1, 10
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 12, 4, ANIM_TARGET, 12, 4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(10, 6, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaEstelar::
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 5
	createsprite gOPYaEstelarSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, -8, 0, 9, 0
	delay 9
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaPrediccion::
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(8, 14, 31)
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -16, ANIM_ATTACKER, 0, -16, 1, 18
	createsprite gOPYaOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 4, ANIM_ATTACKER, 0, 4, 1, 18
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(8, 14, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaImpactoEstelar::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(2, 2, 10)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 24, 4)
	createsprite gOPYaMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	delay 8
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPYaEstelarSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, -8, 0, 8, 0
	delay 8
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 12, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 24, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(2, 2, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_YaUltimo::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(2, 2, 8)
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 24, 4)
	createsprite gOPYaOjoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -16, ANIM_ATTACKER, 0, -16, 1, 14
	createsprite gOPYaFocoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 20
	createsprite gOPYaMiraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 20
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gOPYaFogonazoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, 24, -6, 1, 6
	createsprite gOPYaEstelarSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, -8, 0, 10, 0
	delay 4
	createsprite gOPYaBalaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 20, -6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, -6, ANIM_TARGET, -8, -6, 1, 14
	createsprite gOPYaImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 6, ANIM_TARGET, 8, 6, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 24, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(2, 2, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkPunetazo::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkGuardia::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(20, 20, 24)
	createsprite gOPBkOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -4, ANIM_ATTACKER, 14, -4, 1, 14
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(20, 20, 24)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkGancho::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	createsprite gOPBkEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 8, ANIM_TARGET, -10, 0, 5, 0
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -4, ANIM_TARGET, -6, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-6, y=-4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkEmpuje::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 6
	createsprite gOPBkOndasSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 0, ANIM_TARGET, -6, 0, 6, 0
	delay 6
	createsprite gOPBkPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkPasoFirme::
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER
	createsprite gOPBkPolvoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 16, ANIM_ATTACKER, 0, 16, 1, 12
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -3, -3, 12, ANIM_ATTACKER, 0
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 3, 0, 8, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 14, 2)
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 14, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkDirecto::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPBkEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -12, 0, 4, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 4
	delay 4
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkBloqueo::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(24, 24, 28)
	createsprite gOPBkOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 16, -4, ANIM_ATTACKER, 16, -4, 1, 14
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 12
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(24, 24, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkDoble::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, -6, ANIM_TARGET, -8, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-8, y=-6, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	delay 3
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 4, ANIM_TARGET, 8, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=8, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkUppercut::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, -18, 6, 2
	delay 3
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-10, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 6, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkOnda::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 5
	delay 3
	playsewithpan SE_M_PSYBEAM2, SOUND_PAN_TARGET
	createsprite gOPBkOndasSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -2, ANIM_TARGET, -8, 0, 8, 2
	delay 8
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 0, ANIM_TARGET, -10, 0, 1, 8
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkCarga::
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 6, 2)
	createsprite gOPBkRojoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 16
	createvisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 6, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkContra::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createsprite gOPBkOndasSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -4, ANIM_ATTACKER, 14, -4, 1, 8
	delay 8
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkSuelo::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	delay 4
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_TARGET
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createsprite gOPBkEscombrosSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 6, ANIM_TARGET, 0, 6, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=6, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkFinta::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPBkEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -12, ANIM_ATTACKER, -24, -12, 4, 0
	delay 4
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 4
	delay 4
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkReforzado::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(16, 16, 20)
	delay 6
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 5
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(16, 16, 20)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkSismico::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(8, 4, 0)
	playsewithpan SE_M_EARTHQUAKE, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	delay 4
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, 14, ANIM_TARGET, -12, 14, 1, 16
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 12, 16, ANIM_TARGET, 12, 16, 1, 16
	createsprite gOPBkRocaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -4, ANIM_TARGET, -6, -4, 1, 12
	createsprite gOPBkPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 8, ANIM_TARGET, 8, 8, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=6, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(8, 4, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkDobleGancho::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, -4, ANIM_TARGET, -8, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-8, y=-4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 6, 1
	delay 2
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 5
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 4, ANIM_TARGET, 8, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=8, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkRuptura::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	createsprite gOPBkRocaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -6, ANIM_TARGET, -10, -6, 1, 12
	createsprite gOPBkEscombrosSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, 8, ANIM_TARGET, 6, 8, 1, 12
	delay 6
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkColosal::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(10, 2, 0)
	playsewithpan SE_M_CHARGE, SOUND_PAN_ATTACKER
	createsprite gOPBkRojoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 6, 2)
	delay 12
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 6
	delay 6
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 12, 1
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 14, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 6, 2)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(10, 2, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkCombo::
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 3
	delay 3
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -5, ANIM_TARGET, -10, -5, 1, 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 4, 1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 3
	delay 3
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 5, ANIM_TARGET, 0, 5, 1, 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 4, 1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 3
	delay 3
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, -5, ANIM_TARGET, 10, -5, 1, 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=10, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 4, 1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 3
	delay 3
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 5, ANIM_TARGET, -10, 5, 1, 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 4, 1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 3
	delay 3
	createsprite gOPBkImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -5, ANIM_TARGET, 0, -5, 1, 5
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 4, 1
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 5
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_BkSupremo::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(12, 0, 0)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 4, 0)
	createsprite gOPBkRojoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 18
	delay 14
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPBkEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -14, 0, 5, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 6
	delay 6
	createsprite gOPBkGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	createsprite gOPBkEstallidoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 16
	createsprite gOPBkEscombrosSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 12, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 4, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(12, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoAranazo::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 4
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoSalto::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, 0, -10, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoMordisco::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 4
	delay 4
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPMoImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-4, relative_to=ANIM_TARGET, animation=0
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoColetazo::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	delay 4
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 8, ANIM_TARGET, 0, 8, 1, 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(10, 10, 16)
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(10, 10, 16)
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoAgilidad::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPMoEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -24, 6, ANIM_ATTACKER, 24, 6, 6, 0
	delay 3
	createsprite gOPMoEstelaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 24, -6, ANIM_ATTACKER, -24, -6, 6, 0
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 4, 0, 10, 1
	delay 12
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoVoltereta::
	createsprite gOPMoEspiralSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 8
	delay 6
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, 0, -14, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-4, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoGrito::
	playsewithpan SE_M_SCREECH, SOUND_PAN_ATTACKER
	createsprite gOPBkOndasSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -10, ANIM_TARGET, 0, -4, 10, 2
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 12, 1
	delay 12
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoZarpazo::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 4
	delay 4
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -6, ANIM_TARGET, -6, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-6, y=-6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 3
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, 6, ANIM_TARGET, 6, 6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=6, y=6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoFinta::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPMoNubeSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 10
	createsprite gOPMoEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -10, 0, 5, 0
	delay 5
	createsprite gOPMoImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoRebote::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -18, -14, ANIM_TARGET, -18, -14, 1, 6
	delay 4
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -10, ANIM_TARGET, 0, -10, 1, 6
	delay 4
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 18, -6, ANIM_TARGET, 18, -6, 1, 6
	delay 4
	createsprite gOPMoImpactoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoVeloz::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPMoEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -10, 0, 3, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 3
	delay 3
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoPatada::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, 0, -16, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-6, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoAcrobacia::
	createsprite gOPMoEspiralSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 8
	createsprite gOPMoSaltoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -18, ANIM_ATTACKER, 0, -18, 1, 8
	delay 6
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, -8, -14, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, -4, ANIM_TARGET, -8, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-8, y=-4, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 4, ANIM_TARGET, 8, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=8, y=4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoDistraccion::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gOPMoHuellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -6, ANIM_TARGET, -10, -6, 1, 12
	delay 4
	createsprite gOPMoHuellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 6, ANIM_TARGET, 10, 6, 1, 12
	createsprite gOPMoEspiralSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -16, ANIM_TARGET, 0, -16, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 6, RGB(31, 8, 8)
	delay 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 6, 0, RGB(31, 8, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoPuno::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoSaltoDoble::
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, -10, -10, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 0, ANIM_TARGET, -10, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	delay 2
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, 10, -6, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=10, y=4, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoGiro::
	playsewithpan SE_M_SWIFT, SOUND_PAN_ATTACKER
	createsprite gOPMoEspiralSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 0, ANIM_ATTACKER, 0, 0, 1, 10
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 8, 1
	delay 8
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 4
	delay 4
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, 0, ANIM_TARGET, -6, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-6, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 4, 4, ANIM_TARGET, 4, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=4, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoCarrera::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPMoNubeSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -8, 10, ANIM_ATTACKER, -8, 10, 1, 12
	createsprite gOPMoEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 4, ANIM_TARGET, -10, 4, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 6
	delay 6
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createsprite gOPMoNubeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoCombo::
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, -5, ANIM_TARGET, -10, -5, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 4, ANIM_TARGET, 8, 4, 1, 4
	delay 2
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 5, ANIM_TARGET, 0, 5, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 4
	delay 2
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, -5, ANIM_TARGET, 10, -5, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=10, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, 4, ANIM_TARGET, -8, 4, 1, 4
	delay 2
	playsewithpan SE_M_SCRATCH, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 5, ANIM_TARGET, -10, 5, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-10, y=5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 4, ANIM_TARGET, 8, 4, 1, 4
	delay 2
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -5, ANIM_TARGET, 0, -5, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-5, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 4
	delay 2
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoEmbestida::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gOPMoEstelaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -12, 0, 5, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createsprite gOPMoNubeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 12
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_MoFuria::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(12, 2, 0)
	playsewithpan SE_M_UPROAR, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 6, 0)
	createsprite gOPMoEspiralSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -8, ANIM_ATTACKER, 0, -8, 1, 14
	createsprite gOPBkRojoSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 8, ANIM_ATTACKER, 0, 8, 1, 14
	delay 12
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, -6, ANIM_TARGET, -12, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-12, y=-6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 2
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 6, ANIM_TARGET, 0, 6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 2
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 12, -6, ANIM_TARGET, 12, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=12, y=-6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 2
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createsprite gOPMoTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, 6, ANIM_TARGET, -12, 6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-12, y=6, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 6, 1
	delay 2
	playsewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER
	createsprite gOPMoSaltoSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, -10, ANIM_TARGET, 0, -10, 8, 0
	delay 8
	createsprite gOPMoChispaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	createsprite gOPMoGolpeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 6, 0)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(12, 2, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScMordisco::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 3
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	delay 6
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPScCierraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScColetazo::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gOPScGotaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -16, 10, ANIM_ATTACKER, -16, 10, 1, 10
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 8, 1
	delay 8
	createsprite gOPScSalpicaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -12, 6, ANIM_ATTACKER, -12, 6, 1, 10
	delay 8
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScSalpicadura::
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScGotaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 16, 10, ANIM_ATTACKER, 16, 10, 1, 6
	createsprite gOPScGotaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, 6, ANIM_TARGET, 0, 0, 8, 0
	delay 8
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScGrunido::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPScFaucesSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 10, -10, ANIM_ATTACKER, 10, -10, 1, 16
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 16
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScEmbestida::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gOPScGotaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 12, ANIM_TARGET, -10, 12, 5, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 6
	delay 6
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 6, ANIM_TARGET, 0, 6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScOleaje::
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 16, ANIM_TARGET, 0, 16, 8, 0
	delay 8
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 2, ANIM_TARGET, -10, 2, 1, 10
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 10
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScSumergirse::
	playsewithpan SE_M_DIVE, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 16
	createsprite gOPScSalpicaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 6, ANIM_ATTACKER, 0, 6, 1, 12
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(4, 10, 26)
	delay 16
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScGolpeCola::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 4
	createsprite gOPScGotaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -20, -6, ANIM_TARGET, 10, 4, 5, 0
	delay 5
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 4, 4, ANIM_TARGET, 4, 4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=4, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_VITAL_THROW, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScDentellada::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 3
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -4, -8, ANIM_TARGET, -4, -8, 1, 8
	delay 6
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPScCierraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -4, -4, ANIM_TARGET, -4, -4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-4, y=-4, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, -8, ANIM_TARGET, 6, -8, 1, 8
	delay 6
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScCargaAcuatica::
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 14, ANIM_TARGET, -10, 14, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 4, ANIM_TARGET, 0, 4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScRemolino::
	playsewithpan SE_M_WHIRLPOOL, SOUND_PAN_TARGET
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	delay 4
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 8, ANIM_TARGET, 0, 8, 1, 16
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -2, ANIM_TARGET, 0, -2, 1, 14
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1
	delay 14
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScOleada::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(4, 10, 26)
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 16, ANIM_TARGET, 0, 16, 8, 0
	delay 8
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 2, ANIM_TARGET, -10, 2, 1, 10
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 10
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	delay 4
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScAgitacion::
	playsewithpan SE_M_DRAGON_RAGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(8, 16, 31)
	createsprite gOPScOlaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 14
	createsprite gOPScSalpicaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -14, 4, ANIM_ATTACKER, -14, 4, 1, 10
	createsprite gOPScSalpicaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, 4, ANIM_ATTACKER, 14, 4, 1, 10
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 12, 1
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(8, 16, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScAcecho::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 4, RGB(31, 4, 2)
	createsprite gOPScCierraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 8, -10, ANIM_ATTACKER, 8, -10, 1, 16
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 4, 0, RGB(31, 4, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScMordidaFeroz::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 4, RGB(31, 4, 2)
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 3
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	delay 6
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPScCierraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 12, 1
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 10, ANIM_TARGET, 0, 10, 1, 8
	delay 4
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 4, 0, RGB(31, 4, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScBarrido::
	playsewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 6
	delay 4
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -30, 12, ANIM_TARGET, 30, 12, 8, 0
	delay 8
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -12, 4, ANIM_TARGET, -12, 4, 1, 8
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 12, 4, ANIM_TARGET, 12, 4, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScTifon::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(4, 10, 26)
	playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 20
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 18
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -14, ANIM_TARGET, 0, -14, 1, 16
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1
	delay 6
	playsewithpan SE_M_WHIRLPOOL, SOUND_PAN_TARGET
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScEmbestidaMarina::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(4, 10, 26)
	playsewithpan SE_M_DIVE, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 10
	delay 8
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 12, ANIM_TARGET, -8, 12, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 20, 6
	delay 6
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -8, 2, ANIM_TARGET, -8, 2, 1, 12
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 6, ANIM_TARGET, 8, 6, 1, 12
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 12, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScOleajeGigante::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(4, 10, 26)
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 16, ANIM_TARGET, 0, 16, 10, 0
	delay 10
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 2, ANIM_TARGET, -10, 2, 1, 10
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 10
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -16, ANIM_TARGET, 0, -16, 1, 12
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScFauces::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(10, 0, 0)
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -10, ANIM_TARGET, 0, -10, 1, 14
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	delay 10
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 3
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	delay 6
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPScCierraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 14, 1
	delay 4
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(10, 0, 0)
	waitforvisualfinish
	end

gBattleAnimMove_OP_ScFuria::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 10, 26)
	playsewithpan SE_M_DRAGON_RAGE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 4, 2)
	createsprite gOPScOlaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 14, ANIM_ATTACKER, 0, 14, 1, 14
	delay 10
	playsewithpan SE_M_SURF, SOUND_PAN_ATTACKER
	createsprite gOPScOlaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 16, ANIM_TARGET, 0, 16, 8, 0
	delay 8
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -10, 2, ANIM_TARGET, -10, 2, 1, 10
	createsprite gOPScSalpicaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 10, 4, ANIM_TARGET, 10, 4, 1, 10
	createsprite gOPScOleajeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=4, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_WATERFALL, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 4
	delay 3
	createsprite gOPScFaucesSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -4, ANIM_TARGET, 0, -4, 1, 8
	delay 6
	playsewithpan SE_M_BITE, SOUND_PAN_TARGET
	createsprite gOPScCierraSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	delay 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 4, 2)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 10, 26)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgTajo::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 5
	delay 3
	createsprite gOPHgTajitoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgEmpujon::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gOPHgRafagaSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -12, 0, 4, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPHgPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgIntimidar::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(16, 0, 4)
	createsprite gOPHgDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 10, -16, ANIM_ATTACKER, 10, -16, 1, 14
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(16, 0, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgGuardia::
	playsewithpan SE_M_HARDEN, SOUND_PAN_ATTACKER
	createsprite gOPHgMediaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 12, -4, ANIM_ATTACKER, 12, -4, 1, 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(20, 20, 24)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(20, 20, 24)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgGolpeBajo::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 4, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 4
	delay 4
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 8, ANIM_TARGET, 0, 8, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=8, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgEstocada::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPHgCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 10, 0, ANIM_TARGET, -4, 0, 5, 0
	delay 5
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_HORN_ATTACK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgFinta::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, -24, -10, 4, 0
	delay 4
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 3
	createsprite gOPHgTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, -4, ANIM_TARGET, 6, -4, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=6, y=-4, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgCorteLateral::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHgMediaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -20, 0, ANIM_TARGET, 16, 0, 6, 0
	delay 6
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgPatada::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPHgPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 10, ANIM_TARGET, 0, 10, 1, 10
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -2, ANIM_TARGET, 0, -2, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgDesarme::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHgTajitoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 6, ANIM_TARGET, 8, 6, 1, 8
	delay 4
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_TARGET
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 8, 6, ANIM_TARGET, 30, -24, 10, 0
	delay 10
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgCorteDoble::
	playsewithpan SE_M_CUT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 8, 5
	delay 3
	createsprite gOPHgTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -6, -6, ANIM_TARGET, -6, -6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=-6, y=-6, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 4, 0, 6, 1
	delay 3
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 4, 5
	delay 3
	createsprite gOPHgMediaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 6, 6, ANIM_TARGET, 6, 6, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=6, y=6, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgEmbestida::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPHgPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 10, ANIM_TARGET, 0, 10, 1, 12
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgParada::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createsprite gOPHgMediaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -6, ANIM_ATTACKER, 14, -6, 1, 14
	createsprite gOPHgDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 16, -10, ANIM_ATTACKER, 16, -10, 1, 10
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(24, 24, 28)
	delay 14
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(24, 24, 28)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgContra::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHgDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 14, -6, ANIM_ATTACKER, 14, -6, 1, 8
	delay 8
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 3
	createsprite gOPHgMediaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgTajoFuerte::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 4, RGB(16, 0, 4)
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 3
	createsprite gOPHgVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	createsprite gOPHgTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 4, 4, ANIM_TARGET, 4, 4, 1, 8
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 4, 0, RGB(16, 0, 4)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgPasoRapido::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -20, 4, ANIM_ATTACKER, 20, 4, 6, 0
	delay 4
	createsprite gOPHgRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, -10, 6, ANIM_ATTACKER, -10, 6, 1, 10
	delay 10
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgPomo::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 5, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	delay 5
	createsprite gOPEstrellaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 8
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -6, ANIM_TARGET, 0, -6, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=-6, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgCorteCruzado::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 3
	createsprite gOPHgCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -16, -16, ANIM_TARGET, 8, 8, 5, 0
	createsprite gOPHgVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 16, -16, ANIM_TARGET, -8, 8, 5, 0
	delay 6
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 9, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgSorpresa::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgRafagaSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, 0, ANIM_ATTACKER, -20, 0, 4, 0
	delay 6
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 4, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 4
	delay 4
	createsprite gOPHgTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	createsprite gOPHgPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 12, ANIM_TARGET, 0, 12, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgCertero::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(2, 2, 8)
	playsewithpan SE_M_DETECT, SOUND_PAN_ATTACKER
	createsprite gOPHgDestelloSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	delay 10
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 4, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 16, 4
	delay 4
	createsprite gOPHgVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -24, -8, ANIM_TARGET, 12, 6, 5, 0
	delay 5
	createsprite gOPHgTajoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 10, 0, 12, 1
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(2, 2, 8)
	waitforvisualfinish
	end

gBattleAnimMove_OP_HgBandido::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 10, RGB(12, 0, 2)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(28, 2, 6)
	createsprite gOPHgDestelloSpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 10, -14, ANIM_ATTACKER, 10, -14, 1, 12
	delay 12
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHgCarreraSpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 0, 0, ANIM_TARGET, -16, 0, 5, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 5
	delay 5
	createsprite gOPHgCorteSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, -16, -16, ANIM_TARGET, 8, 8, 4, 0
	createsprite gOPHgVientoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 16, -16, ANIM_TARGET, -8, 8, 4, 0
	delay 4
	createsprite gOPHgMediaSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	createsprite gOPHgPolvoSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 14, ANIM_TARGET, 0, 14, 1, 14
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 16, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(28, 2, 6)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 10, 0, RGB(12, 0, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo01::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo02::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo02SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo03::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo03SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo04::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo04SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo05::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo05SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo06::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPZo06SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPZo06SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo07::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo07SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo08::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo08SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo08SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo09::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo09SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo09SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo10::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo10SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo11::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPZo11SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPZo11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo12::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 10, 2)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(6, 28, 6)
	createsprite gOPZo12SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPZo12SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(6, 28, 6)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 10, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo13::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPZo13SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPZo13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo14::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo14SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo15::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo15SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo15SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo16::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo16SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo16SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo17::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPZo17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo18::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPZo18SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo19::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 10, 2)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(6, 28, 6)
	createsprite gOPZo19SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPZo19SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo19SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(6, 28, 6)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 10, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo20::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPZo20SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Zo21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 10, 2)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(6, 28, 6)
	createsprite gOPZo21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPZo21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPZo21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(6, 28, 6)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 10, 2)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na01::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPNa01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na02::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPNa02SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na03::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPNa03SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na04::
	playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER
	createsprite gOPNa04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	delay 6
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na05::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPNa05SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na06::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPNa06SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na07::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPNa07SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na08::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPNa08SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa08SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na09::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPNa09SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa09SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na10::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPNa10SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na11::
	playsewithpan SE_M_GUST, SOUND_PAN_ATTACKER
	createsprite gOPNa11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	delay 6
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na12::
	playsewithpan SE_M_THUNDER_WAVE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(4, 4, 10)
	createsprite gOPNa12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -40, ANIM_TARGET, 0, -2, 8, 0
	delay 8
	createsprite gOPNa12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na13::
	playsewithpan SE_M_THUNDER_WAVE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(4, 4, 10)
	createsprite gOPNa13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -40, ANIM_TARGET, 0, -2, 8, 0
	delay 8
	createsprite gOPNa13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na14::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPNa14SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na15::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPNa15SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa15SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na16::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPNa16SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa16SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na17::
	playsewithpan SE_M_THUNDER_WAVE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(4, 4, 10)
	createsprite gOPNa17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -40, ANIM_TARGET, 0, -2, 8, 0
	delay 8
	createsprite gOPNa17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na18::
	playsewithpan SE_M_THUNDER_WAVE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(4, 4, 10)
	createsprite gOPNa18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -40, ANIM_TARGET, 0, -2, 8, 0
	delay 8
	createsprite gOPNa18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na19::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPNa19SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na20::
	playsewithpan SE_M_THUNDER_WAVE, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 6, RGB(4, 4, 10)
	createsprite gOPNa20SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -40, ANIM_TARGET, 0, -2, 8, 0
	delay 8
	createsprite gOPNa20SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	playsewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 12, 1
	delay 6
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 6, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Na21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 2, 10)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 28, 4)
	createsprite gOPNa21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_HYPER_BEAM, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPNa21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPNa21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 28, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 2, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb01::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb02::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb02SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb03::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb03SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb04::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb05::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb05SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb06::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb06SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb07::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb08::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPKb08SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPKb08SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb09::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb09SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb10::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb10SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb11::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPKb11SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPKb11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb12::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPKb12SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPKb12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb13::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb13SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb14::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb14SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb15::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb15SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb16::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPKb16SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb17::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb18::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb19::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createsprite gOPKb19SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(10, 20, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(10, 20, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb20::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPKb20SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Kb21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(2, 6, 14)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(10, 20, 31)
	createsprite gOPKb21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPKb21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPKb21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(10, 20, 31)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(2, 6, 14)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He01::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPHe01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He02::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHe02SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He03::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHe03SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He04::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPHe04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He05::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPHe05SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He06::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPHe06SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_He07::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He08::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe08SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He09::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHe09SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He10::
	playsewithpan SE_M_REFLECT, SOUND_PAN_ATTACKER
	createsprite gOPHe10SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(10, 20, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(10, 20, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He11::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He12::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPHe12SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPHe12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He13::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He14::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHe14SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPHe14SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He15::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe15SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He16::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe16SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He17::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHe17SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He18::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPHe18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He19::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPHe19SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPHe19SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_He20::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPHe20SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_He21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(2, 4, 12)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(14, 20, 31)
	createsprite gOPHe21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPHe21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPHe21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(14, 20, 31)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(2, 4, 12)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg01::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg02::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg02SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg03::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPMg03SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg04::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg05::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg05SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg06::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg06SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg07::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPMg07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg08::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPMg08SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg09::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPMg09SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPMg09SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg10::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPMg10SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPMg10SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg11::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg12::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg12SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg13::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg14::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg14SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg15::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg15SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg16::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPMg16SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg17::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPMg17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg18::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPMg18SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPMg18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg19::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg19SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg20::
	playsewithpan SE_M_RAZOR_WIND, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPMg20SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_CUT, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Mg21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(4, 4, 10)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(20, 22, 28)
	createsprite gOPMg21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPMg21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPMg21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=2
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(20, 22, 28)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(4, 4, 10)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av01::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv01SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av02::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv02SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av03::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 10, 5
	delay 3
	createsprite gOPAv03SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 5, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av04::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv04SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av05::
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createsprite gOPAv05SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, -8, ANIM_TARGET, 0, -8, 1, 18
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1
	delay 18
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av06::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPAv06SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av07::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPAv07SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPAv07SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av08::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv08SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av09::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv09SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av10::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv10SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av11::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPAv11SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPAv11SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av12::
	playsewithpan SE_M_SWORDS_DANCE, SOUND_PAN_ATTACKER
	createsprite gOPAv12SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -6, ANIM_ATTACKER, 0, -6, 1, 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 6, RGB(31, 31, 31)
	delay 18
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 6, 0, RGB(31, 31, 31)
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av13::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv13SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av14::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPAv14SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPAv14SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av15::
	playsewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 6, 4
	createsprite gOPAv15SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPAv15SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 8
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av16::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv16SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_MEGA_KICK, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av17::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPAv17SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPAv17SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av18::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv18SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av19::
	playsewithpan SE_M_DOUBLE_TEAM, SOUND_PAN_ATTACKER
	createsprite gOPAv19SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, -10, 0, ANIM_TARGET, -14, 0, 6, 0
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 18, 6
	delay 6
	createsprite gOPAv19SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 10
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 7, 0, 10, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av20::
	playsewithpan SE_M_TAKE_DOWN, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 12, 5
	delay 5
	createsprite gOPAv20SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 14
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 6, 0, 8, 1
	waitforvisualfinish
	end

gBattleAnimMove_OP_Av21::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 12, RGB(10, 2, 8)
	playsewithpan SE_M_LEER, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 0, 8, RGB(31, 20, 4)
	createsprite gOPAv21SpriteTemplate, ANIM_ATTACKER, 2, ANIM_ATTACKER, 0, -10, ANIM_ATTACKER, 0, -10, 1, 16
	delay 16
	playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_ATTACKER
	createsprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, 14, 5
	createsprite gOPAv21SpriteTemplate, ANIM_TARGET, 2, ANIM_ATTACKER, 16, -4, ANIM_TARGET, 0, 0, 10, 0
	delay 10
	createsprite gOPAv21SpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, 0, 0, ANIM_TARGET, 0, 0, 1, 16
	createvisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0
	playsewithpan SE_M_EXPLOSION, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 12, 0, 16, 1
	delay 8
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_ATTACKER, 2, 8, 0, RGB(31, 20, 4)
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 12, 0, RGB(10, 2, 8)
	waitforvisualfinish
	end

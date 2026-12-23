#include "constants/scrcmd.h"
#include "fielddata/script/scr_seq/event_T23R0501.h"
#include "msgdata/msg/msg_0571_T23R0501.h"
#include "macros/script.inc"

// One-Piecemon: prueba del PARTYS BAR (Villa Foosha) sobre la casa de Kurt.

	ScrDef scr_seq_T23R0501_000
	ScrDef scr_seq_T23R0501_001
	ScrDef scr_seq_T23R0501_002
	ScrDef scr_seq_T23R0501_003
	ScrDef scr_seq_T23R0501_004
	ScrDef scr_seq_T23R0501_005
	ScrDef scr_seq_T23R0501_006
	ScrDefEnd

scr_seq_T23R0501_000:
	End

scr_seq_T23R0501_001:
	PlaySE SEQ_SE_DP_SELECT
	LockAll
	FacePlayer
	NPCMsg msg_0571_T23R0501_00000
	WaitButton
	CloseMsg
	ReleaseAll
	End

scr_seq_T23R0501_002:
	PlaySE SEQ_SE_DP_SELECT
	LockAll
	FacePlayer
	NPCMsg msg_0571_T23R0501_00001
	WaitButton
	CloseMsg
	ReleaseAll
	End

scr_seq_T23R0501_003:
	PlaySE SEQ_SE_DP_SELECT
	LockAll
	FacePlayer
	NPCMsg msg_0571_T23R0501_00002
	WaitButton
	CloseMsg
	ReleaseAll
	End

scr_seq_T23R0501_004:
	PlaySE SEQ_SE_DP_SELECT
	LockAll
	FacePlayer
	NPCMsg msg_0571_T23R0501_00003
	WaitButton
	CloseMsg
	ReleaseAll
	End

scr_seq_T23R0501_005:
	End

scr_seq_T23R0501_006:
	End

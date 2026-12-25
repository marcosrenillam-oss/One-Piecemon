#include "location_backup.h"

#include "global.h"

#include "constants/maps.h"

#include "field_system.h"
#include "save_local_field_data.h"

static const Location sLocation_PlayerRoom = {
    .mapId = MAP_NEW_BARK, // One-Piecemon: Villa Foosha
    .warpId = 0xFFFFFFFF,
    .x = 55, // 23 en el plano, más las 32 del borde de mar y bosque
    .y = 80, // 16 en el plano, más las 32 del borde y las 32 del monte
    .direction = 0x00000000,
};

static const Location sLocation_OutsidePlayerHome = {
    .mapId = MAP_NEW_BARK,
    .warpId = 0xFFFFFFFF,
    .x = 0x000002B7,
    .y = 0x0000018D,
    .direction = 0x00000001,
};

void Location_SetToPlayerRoom(Location *dest) {
    const Location *src = &sLocation_PlayerRoom;
    *dest = *src;
}

void Location_SetToOutsidePlayerHome(Location *dest) {
    const Location *src = &sLocation_OutsidePlayerHome;
    *dest = *src;
}

void Save_SetPositionToPlayerRoom(SaveData *saveData) {
    Location *position = LocalFieldData_GetCurrentPosition(Save_LocalFieldData_Get(saveData));
    Location_SetToPlayerRoom(position);
}

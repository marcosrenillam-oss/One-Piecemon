// One-Piecemon headless recorder: runs a GBA ROM with libmgba following an
// input script and writes raw video frames (RGB0) and raw audio (s16le stereo).
// Usage: recorder ROM SCRIPT VIDEO_OUT AUDIO_OUT [SHOT_DIR]
// Script commands (one per line, '#' comments):
//   wait N            run N frames with no keys
//   press KEY [N]     hold KEY for N frames (default 6), then release 6 frames
//   hold KEY N        hold KEY for N frames (no release padding)
//   mash KEY TIMES    press KEY TIMES times (6 on / 10 off)
//   shot NAME         save current frame as SHOT_DIR/NAME.ppm
//   fast N            run N frames without recording (skip boring parts)
//   peek ADDR N       print N bytes of memory at hex ADDR
// KEY: A B SELECT START RIGHT LEFT UP DOWN R L (combine with '+', e.g. B+UP)
#include <mgba/core/core.h>
#include <mgba/core/blip_buf.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <mgba/core/interface.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

static struct mCore* core;
static color_t* buf;
static unsigned W, H;
static FILE *vout, *aout;
static const char* shotDir = ".";
static int16_t samples[4096 * 2];
static int recording = 1;

static void quietLog(struct mLogger* l, int c, enum mLogLevel lv, const char* f, va_list a) {
	(void) l; (void) c; (void) lv; (void) f; (void) a;
}
static struct mLogger logger = { .log = quietLog };

static uint32_t parseKeys(const char* s) {
	static const char* names[] = { "A", "B", "SELECT", "START", "RIGHT", "LEFT", "UP", "DOWN", "R", "L" };
	uint32_t k = 0;
	char tmp[64];
	strncpy(tmp, s, 63); tmp[63] = 0;
	for (char* t = strtok(tmp, "+"); t; t = strtok(NULL, "+")) {
		int found = 0;
		for (int i = 0; i < 10; ++i) if (!strcasecmp(t, names[i])) { k |= 1u << i; found = 1; }
		if (!found) fprintf(stderr, "unknown key %s\n", t);
	}
	return k;
}

static void frame(uint32_t keys) {
	core->setKeys(core, keys);
	core->runFrame(core);
	struct blip_t* L = core->getAudioChannel(core, 0);
	struct blip_t* R = core->getAudioChannel(core, 1);
	int avail = blip_samples_avail(L);
	while (avail > 0) {
		int n = avail > 4096 ? 4096 : avail;
		blip_read_samples(L, samples, n, 1);
		blip_read_samples(R, samples + 1, n, 1);
		if (recording) fwrite(samples, 4, n, aout);
		avail -= n;
	}
	if (recording) fwrite(buf, 4, W * H, vout);
}

static void shot(const char* name) {
	char path[512];
	snprintf(path, sizeof(path), "%s/%s.ppm", shotDir, name);
	FILE* f = fopen(path, "wb");
	if (!f) return;
	fprintf(f, "P6\n%u %u\n255\n", W, H);
	for (unsigned i = 0; i < W * H; ++i) {
		uint32_t c = buf[i];
		unsigned char px[3] = { c & 0xFF, (c >> 8) & 0xFF, (c >> 16) & 0xFF };
		fwrite(px, 1, 3, f);
	}
	fclose(f);
}

int main(int argc, char** argv) {
	if (argc < 5) { fprintf(stderr, "usage: %s ROM SCRIPT VIDEO AUDIO [SHOTDIR]\n", argv[0]); return 1; }
	if (argc > 5) shotDir = argv[5];
	mLogSetDefaultLogger(&logger);
	core = mCoreFind(argv[1]);
	if (!core || !core->init(core)) { fprintf(stderr, "core init failed\n"); return 1; }
	mCoreInitConfig(core, NULL);
	core->desiredVideoDimensions(core, &W, &H);
	buf = calloc(W * H, sizeof(color_t));
	core->setVideoBuffer(core, buf, W);
	core->setAudioBufferSize(core, 4096);
	blip_set_rates(core->getAudioChannel(core, 0), core->frequency(core), 32768);
	blip_set_rates(core->getAudioChannel(core, 1), core->frequency(core), 32768);
	if (!mCoreLoadFile(core, argv[1])) { fprintf(stderr, "load failed\n"); return 1; }
	mCoreAutoloadSave(core);
	// Reloj fijo (1 de junio de 2026, 10:00) que avanza con el tiempo emulado:
	// así el azar del juego no depende de la hora real y los vídeos se repiten igual.
	core->rtc.override = RTC_FAKE_EPOCH;
	core->rtc.value = 1780308000000LL;
	core->reset(core);
	vout = fopen(argv[3], "wb");
	aout = fopen(argv[4], "wb");
	FILE* sc = fopen(argv[2], "r");
	if (!sc || !vout || !aout) { fprintf(stderr, "file error\n"); return 1; }
	char line[256];
	long total = 0;
	while (fgets(line, sizeof(line), sc)) {
		char cmd[32] = "", arg1[64] = "";
		int n = -1;
		if (line[0] == '#' || sscanf(line, "%31s", cmd) < 1) continue;
		sscanf(line, "%31s %63s %d", cmd, arg1, &n);
		if (!strcmp(cmd, "wait")) { n = atoi(arg1); for (int i = 0; i < n; ++i) frame(0); total += n; }
		else if (!strcmp(cmd, "fast")) { n = atoi(arg1); recording = 0; for (int i = 0; i < n; ++i) frame(0); recording = 1; }
		else if (!strcmp(cmd, "press")) { uint32_t k = parseKeys(arg1); if (n < 0) n = 6; for (int i = 0; i < n; ++i) frame(k); for (int i = 0; i < 6; ++i) frame(0); total += n + 6; }
		else if (!strcmp(cmd, "hold")) { uint32_t k = parseKeys(arg1); for (int i = 0; i < n; ++i) frame(k); total += n; }
		else if (!strcmp(cmd, "mash")) { uint32_t k = parseKeys(arg1); for (int j = 0; j < n; ++j) { for (int i = 0; i < 6; ++i) frame(k); for (int i = 0; i < 10; ++i) frame(0); } total += 16 * n; }
		else if (!strcmp(cmd, "shot")) shot(arg1);
		else if (!strcmp(cmd, "rec")) recording = strcmp(arg1, "off") != 0;   /* rec off / rec on: tramos sin grabar */
		else if (!strcmp(cmd, "grid")) {   /* grid X Y: valor del mapa (gBackupMapLayout) en la casilla X,Y del mapa actual */
			int x = atoi(arg1), y = n;
			uint32_t w = core->busRead32(core, 0x03002380), map = core->busRead32(core, 0x03002380 + 8);
			fprintf(stderr, "grid %d,%d = 0x%04x (ancho %d)\n", x, y, core->busRead16(core, map + 2 * ((y + 7) * w + x + 7)), w);
		}
		else if (!strcmp(cmd, "oam")) {   /* oam: lista los sprites visibles */
			for (int i = 0; i < 128; ++i) {
				uint16_t a0 = core->busRead16(core, 0x07000000 + i * 8), a1 = core->busRead16(core, 0x07000002 + i * 8), a2 = core->busRead16(core, 0x07000004 + i * 8);
				if ((a0 & 0x300) == 0x200) continue;
				fprintf(stderr, "oam %d: x=%d y=%d shape=%d size=%d tile=%d pal=%d prio=%d\n", i, a1 & 0x1FF, a0 & 0xFF, a0 >> 14, a1 >> 14, a2 & 0x3FF, a2 >> 12, (a2 >> 10) & 3);
			}
		}
		else if (!strcmp(cmd, "pos")) {   /* pos: escribe dónde está el jugador (grupo, mapa, x, y) */
			uint32_t sb1 = core->busRead32(core, 0x03005044);   /* gSaveBlock1Ptr */
			fprintf(stderr, "pos %s: mapa %d.%d x=%d y=%d\n", arg1, (int8_t) core->busRead8(core, sb1 + 4), (int8_t) core->busRead8(core, sb1 + 5),
			        (int16_t) core->busRead16(core, sb1), (int16_t) core->busRead16(core, sb1 + 2));
		}
		else if (!strcmp(cmd, "savestate")) {   /* savestate FICHERO: guarda el estado (para no repetir el prólogo) */
			size_t sz = core->stateSize(core);
			void* st = malloc(sz);
			core->saveState(core, st);
			FILE* f = fopen(arg1, "wb");
			if (f) { fwrite(st, 1, sz, f); fclose(f); }
			free(st);
		}
		else if (!strcmp(cmd, "loadstate")) {   /* loadstate FICHERO: sigue desde un estado guardado */
			size_t sz = core->stateSize(core);
			void* st = malloc(sz);
			FILE* f = fopen(arg1, "rb");
			if (f && fread(st, 1, sz, f) == sz) core->loadState(core, st);
			else fprintf(stderr, "loadstate %s failed\n", arg1);
			if (f) fclose(f);
			free(st);
		}
		else if (!strcmp(cmd, "peek")) {   /* peek DIRECCION N: N bytes de memoria (hex) */
			uint32_t a = strtoul(arg1, NULL, 16);
			fprintf(stderr, "peek %08x:", a);
			for (int i = 0; i < (n > 0 ? n : 16); ++i) fprintf(stderr, " %02x", core->busRead8(core, a + i));
			fprintf(stderr, "\n");
		}
		else fprintf(stderr, "unknown command %s\n", cmd);
	}
	fprintf(stderr, "recorded %ld frames (%ux%u)\n", total, W, H);
	fclose(vout); fclose(aout);
	core->deinit(core);
	return 0;
}

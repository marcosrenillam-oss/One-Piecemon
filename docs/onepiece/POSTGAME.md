# Postgame

Hecho. Se abre al ganar a Loki (la última bandera). Cómo se juega, en `COMO_JUGAR.md`; aquí, dónde está cada cosa.

- **Reclutar rivales**: `op_tools/heartgold/refugio.py`. `fichables()` saca la lista (322) de los combates de todas
  las islas: añadir un rival a una isla lo hace reclutable sin tocar nada más. La revancha sale del propio guion del rival
  (`gente.py`, rama del ya vencido).
- **Isla Sobremesa**: `op_tools/heartgold/arcos/a48.py`. Tiene 14 sitios (`fichaje`) que se llenan, al entrar, con
  reclutados al azar; los que sobran se esconden.
- **El Corro**: rondas de cuatro combates y rival sorpresa (`refugio.Guiones.juez`).
- **Relevo del barco**: `op_tools/heartgold/relevo.py`. Quien no cabe en la banda espera a bordo.

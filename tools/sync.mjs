#!/usr/bin/env node
// Aktif izleme: kayıt ↔ Kaneo kartları ↔ çalışan servisler. MCP'ye yalnız okuma (health, initialize, tools/list).
// Kaneo'ya sıralı ve sınırlı istek (lib.mjs K: her çağrı öncesi 300 ms, 429'da geri çekilme). Sır yazmaz.
//   node tools/sync.mjs            -> rapor + gerekirse workspace başına tek yorum
//   node tools/sync.mjs --dry      -> yalnız rapor, Kaneo'ya yazmaz
import { readFileSync, writeFileSync, existsSync, appendFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { K, comment, docker, redact, tz, sleep } from "/Users/alicopur/kaneo-pm-work/local-env/lib.mjs";
const REG = "/Users/alicopur/kaneo-pm-work/api-registry";
const DRY = process.argv.includes("--dry");
const cat = JSON.parse(readFileSync(`${REG}/catalog/catalog.json`, "utf8"));
const localEnv = JSON.parse(readFileSync("/Users/alicopur/kaneo-pm-work/local-env/state.json", "utf8")).localEnv ?? {};
const STATE = `${REG}/reports/state.json`;
const state = existsSync(STATE) ? JSON.parse(readFileSync(STATE, "utf8")) : { hashes: {} };
const keys = JSON.parse(readFileSync(`${REG}/.secrets/consumers.json`, "utf8"));
const findings = {}; // wsId -> [text]
const add = (ws, t) => (findings[ws] ??= []).push(t);
const live = { at: new Date().toISOString(), mcp: {}, gateway: {}, kaneo: {} };
async function mcp(port) {
  const h = { "content-type": "application/json", accept: "application/json, text/event-stream" };
  const rpc = async (body) => { const r = await fetch(`http://127.0.0.1:${port}/mcp`, { method: "POST", headers: h, body: JSON.stringify(body), signal: AbortSignal.timeout(8000) });
    let t = await r.text(); for (const l of t.split("\n")) if (l.startsWith("data:")) t = l.slice(5); return JSON.parse(t); };
  try {
    const hs = (await fetch(`http://127.0.0.1:${port}/health`, { signal: AbortSignal.timeout(4000) })).status;
    const i = await rpc({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26", capabilities: {}, clientInfo: { name: "api-registry-sync", version: "1" } } });
    const l = await rpc({ jsonrpc: "2.0", id: 2, method: "tools/list" });
    return { health: hs === 200 ? "up" : `http ${hs}`, version: i.result?.serverInfo?.version ?? "unknown", tools: (l.result?.tools ?? []).map((t) => t.name) };
  } catch (e) { return { health: "down", version: "unknown", tools: [], error: e.name }; }
}
// 1) MCP servers in registry
const allMcp = [];
for (const t of cat.tribes) for (const m of t.sharedMcp) allMcp.push({ ...m, ws: t.kaneoWorkspaceId, owner: t.name });
for (const p of cat.products) for (const m of p.mcpServers) allMcp.push({ ...m, ws: p.workspace.kaneoWorkspaceId, owner: p.name });
for (const m of allMcp) {
  const r = await mcp(m.port); live.mcp[m.id] = r;
  if (r.health !== "up") add(m.ws, `${m.owner}: kayıtlı MCP sunucusu ${m.name} (port ${m.port}) yanıt vermiyor (kayıtlı ama ölü).`);
  else {
    const gone = m.tools.filter((x) => !r.tools.includes(x)), nu = r.tools.filter((x) => !m.tools.includes(x));
    if (gone.length || nu.length) add(m.ws, `${m.owner}: ${m.name} araç listesi değişti (yeni: ${nu.join(", ") || "yok"}; kaybolan: ${gone.join(", ") || "yok"}). Kaydı yenileyin.`);
    if (r.version !== m.version) add(m.ws, `${m.owner}: ${m.name} sürümü ${m.version} → ${r.version}.`);
  }
}
// 2) running but unregistered MCP/API containers (read-only docker ps)
const regPorts = new Set(allMcp.map((m) => m.port));
const ps = await docker(["ps", "--format", "{{.Names}}\t{{.Ports}}"]);
const unreg = [];
for (const line of ps.out.split("\n").filter(Boolean)) {
  const [name, ports] = line.split("\t");
  const hp = [...(ports ?? "").matchAll(/127\.0\.0\.1:(\d+)->/g)].map((x) => +x[1]);
  if (/^agent-squads-mcp-/.test(name) && !hp.some((p) => regPorts.has(p))) unreg.push(`${name} (${hp.join(",")})`);
  if (!/^agent-squads-|^apigw-/.test(name) && hp.some((p) => p >= 7100 && p <= 7199)) unreg.push(`${name} (${hp.join(",")})`);
}
live.unregistered = unreg;
for (const u of unreg) add(cat.tribes[0].kaneoWorkspaceId, `Kayıt dışı çalışan MCP/API konteyneri: ${u}. Kayda eklenmeli ya da sahibi belirlenmeli.`);
// 3) gateway health (status + prometheus) and one authenticated read through the gateway
try {
  const st = await (await fetch("http://127.0.0.1:8802/status", { signal: AbortSignal.timeout(4000) })).json();
  const mt = await (await fetch("http://127.0.0.1:8802/metrics", { signal: AbortSignal.timeout(4000) })).text();
  const ups = {}; for (const x of mt.matchAll(/kong_upstream_target_health\{upstream="([^"]+)",target="([^"]+)",address="[^"]*",state="(\w+)"[^}]*\} 1/g)) ups[x[1]] = x[3];
  const r = await fetch("http://127.0.0.1:8800/registry", { headers: { apikey: keys["kai-monitor"] }, signal: AbortSignal.timeout(5000) });
  live.gateway = { up: true, configHash: st.configuration_hash, upstreams: ups, registryIndex: r.status };
  const bad = Object.entries(ups).filter(([, s]) => s !== "healthy");
  if (bad.length) add(cat.tribes[0].kaneoWorkspaceId, `Gateway: sağlıksız upstream: ${bad.map(([u, s]) => `${u}=${s}`).join(", ")}.`);
  if (r.status !== 200) add(cat.tribes[0].kaneoWorkspaceId, `Gateway kayıt API'si ${r.status} döndü.`);
} catch (e) { live.gateway = { up: false, error: e.name }; add(cat.tribes[0].kaneoWorkspaceId, "Gateway (127.0.0.1:8800) yanıt vermiyor."); }
// 4) Kaneo: product/domain cards vs registry (sequential, ~3 calls per workspace)
for (const t of cat.tribes) {
  const ws = t.kaneoWorkspaceId; const products = cat.products.filter((p) => p.workspace.kaneoWorkspaceId === ws);
  const known = new Set([...products.flatMap((p) => [...p.kaneo.productCards.map((c) => c.taskId), ...p.kaneo.domainCards.map((c) => c.taskId)]), ...(t.unplacedKaneoCards ?? []).map((c) => c.taskId)]);
  const r = await K("GET", `/project?workspaceId=${ws}`); const projs = Array.isArray(r.data) ? r.data : r.data?.items ?? [];
  const seen = new Set();
  for (const pr of projs.filter((x) => ["PRD", "DOM"].includes(x.slug))) {
    const { data } = await K("GET", `/task/tasks/${pr.id}`); const tasks = [];
    const walk = (o) => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === "object") { if (o.id && o.title && o.projectId) tasks.push(o); else Object.values(o).forEach(walk); } }; walk(data);
    for (const x of tasks) { seen.add(x.id); if (!known.has(x.id)) add(ws, `${t.name}: Kaneo'da kayıtta olmayan kart: ${pr.slug}-${x.number} "${x.title}". Hangi ürüne ait olduğu kayda işlenmeli.`); }
    await sleep(500);
  }
  for (const id of known) if (!seen.has(id)) add(ws, `${t.name}: kayıttaki Kaneo kartı (${id}) artık panoda yok (ölü bağlantı).`);
  live.kaneo[ws] = { cards: seen.size, registered: known.size };
}
// report
const lines = [`# Kayıt senkron raporu — ${tz()}`, "", `MCP: ${Object.values(live.mcp).filter((x) => x.health === "up").length}/${allMcp.length} ayakta · Gateway: ${live.gateway.up ? "ayakta" : "KAPALI"} · Kayıt dışı konteyner: ${unreg.length}`, ""];
for (const t of cat.tribes) { const f = findings[t.kaneoWorkspaceId] ?? []; lines.push(`## ${t.name}`, ...(f.length ? f.map((x) => `- ${x}`) : ["- Sorun yok."]), ""); }
writeFileSync(`${REG}/reports/sync-latest.md`, redact(lines.join("\n")));
writeFileSync(`${REG}/catalog/status.json`, JSON.stringify(live, null, 1));
// one comment per workspace, only when the finding set changed and is not empty
for (const t of cat.tribes) {
  const ws = t.kaneoWorkspaceId; const f = findings[ws] ?? [];
  const h = createHash("sha256").update(f.join("\n")).digest("hex").slice(0, 16);
  if (DRY || state.hashes[ws] === h) continue;
  state.hashes[ws] = h;
  if (!f.length || !localEnv[ws]) continue;
  const txt = `API ve MCP kayıt deposu izleme notu (${tz()}):\n\n${f.map((x) => `- ${x}`).join("\n")}\n\nAyrıntı: ~/kaneo-pm-work/api-registry/reports/sync-latest.md. Bu not yalnız durum değişince yazılır.`;
  await comment(localEnv[ws], redact(txt));
}
writeFileSync(STATE, JSON.stringify(state, null, 1));
appendFileSync(`${REG}/reports/sync.log`, `${new Date().toISOString()} mcp_up=${Object.values(live.mcp).filter((x) => x.health === "up").length}/${allMcp.length} gw=${live.gateway.up} findings=${Object.values(findings).flat().length}${DRY ? " dry" : ""}\n`);
console.log(lines.join("\n"));

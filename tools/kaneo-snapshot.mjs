// Read-only Kaneo snapshot of PRD/DOM/OPS boards per workspace. Rate-limited, sequential.
import { client } from "/Users/alicopur/Downloads/kaneo/deploy/agent-squads/lib.mjs";
import { limited } from "/Users/alicopur/kaneo-pm-work/backlog-move/rl.mjs";
import { readFileSync, writeFileSync } from "node:fs";
const kai = JSON.parse(readFileSync("/Users/alicopur/kaneo-pm-work/.kai.json","utf8"));
const call = limited(client({ apiKey: kai.apiKey }));
const WS = ["MjZBRLwv4FQa7jCsowZJmJByHUNP6V6X","WRGb0oXOhC03sraPs6qAGytC22bBW2W6","Ozr8P1SdmnIfNyDc9eD12OnevPNSEZ20","cWAponugM4pdsuAQteXTFE0HmWb7Ii64","KaVXnxptiDNl8u2FHNLNhCad7Ot28184"];
const out = { at: new Date().toISOString(), workspaces: [] };
for (const ws of WS) {
  const { data: w } = await call("GET", `/workspace/${ws}`);
  const { data: ps } = await call("GET", `/project?workspaceId=${ws}`);
  const projects = (Array.isArray(ps) ? ps : ps.items ?? ps.projects ?? []).map(p => ({ id: p.id, slug: p.slug, name: p.name }));
  const boards = {};
  for (const p of projects) {
    if (!/^(PRD|DOM)$/.test(p.slug)) continue;
    const { data } = await call("GET", `/task/tasks/${p.id}`);
    const tasks = []; const walk = o => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === "object") { if (o.id && o.title && o.projectId) tasks.push(o); else Object.values(o).forEach(walk); } }; walk(data);
    boards[p.slug] = tasks.map(t => ({ id: t.id, number: t.number, title: t.title, status: t.status, description: (t.description || "").slice(0, 4000) }));
  }
  out.workspaces.push({ id: ws, name: w?.name, projects, boards });
}
writeFileSync(new URL("./.cache-kaneo/snapshot.json", import.meta.url), JSON.stringify(out, null, 1));
for (const w of out.workspaces) console.log(w.name, w.projects.map(p => p.slug).join(","), Object.entries(w.boards).map(([k, v]) => k + ":" + v.length).join(" "));

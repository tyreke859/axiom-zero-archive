import { Page, Section, Table, Text, Select, Input, Callout, Button, BulletList, Grid, Properties, useGrokTheme, useMemo, useState } from "grok/canvas";
import type { ReactNode, ListItem } from "grok/canvas";

type Entry = [string, string] | [string, string, string];
type Data = { updated: string; threadsIntro: string; threads: string[][]; entries: Entry[] };

/*__DATA__*/

function inline(s: string): ReactNode[] {
  const out: ReactNode[] = [];
  const re = /(\*\*[^*]+?\*\*|`[^`]+`|\*[^*\s][^*]*?\*)/g;
  let last = 0; let m: RegExpExecArray | null; let k = 0;
  while ((m = re.exec(s))) {
    if (m.index > last) out.push(s.slice(last, m.index));
    const t = m[0];
    if (t.startsWith("**")) out.push(<strong key={k++}>{t.slice(2, -2)}</strong>);
    else if (t.startsWith("`")) out.push(<code key={k++}>{t.slice(1, -1)}</code>);
    else out.push(<em key={k++}>{t.slice(1, -1)}</em>);
    last = m.index + t.length;
  }
  if (last < s.length) out.push(s.slice(last));
  return out;
}

function cells(line: string): string[] {
  return line.trim().replace(/^\|/, "").replace(/\|$/, "").split(" | ").map((c) => c.trim());
}

function Body({ text }: { text: string }) {
  const t = useGrokTheme();
  const pre = { fontFamily: t.font.mono, fontSize: t.font.code.fontSize, whiteSpace: "pre-wrap" as const, background: t.bg.subtle, padding: 12, borderRadius: t.radius.md, margin: 0, overflowX: "auto" as const };
  const lines = text.split("\n");
  const blocks: ReactNode[] = [];
  let i = 0; let k = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (!l.trim()) { i++; continue; }
    if (l.trim().startsWith("```")) {
      const buf: string[] = []; i++;
      while (i < lines.length && !lines[i].trim().startsWith("```")) buf.push(lines[i++]);
      i++;
      blocks.push(<pre key={k++} style={pre}>{buf.join("\n")}</pre>);
      continue;
    }
    if (l.trim().startsWith("|")) {
      const rows: string[][] = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) {
        if (!/^\|?[\s:|-]+$/.test(lines[i].trim())) rows.push(cells(lines[i]));
        i++;
      }
      const head = rows[0] || [];
      blocks.push(<Table key={k++} columns={head} rows={rows.slice(1).map((r) => r.map((c) => <span>{inline(c)}</span>))} />);
      continue;
    }
    const lm = /^(\s*)[-*] (.*)$/.exec(l);
    if (lm) {
      const root: { items: ListItem[] }[] = [];
      const top: ListItem[] = [];
      const stack: { depth: number; items: ListItem[] }[] = [{ depth: -1, items: top }];
      while (i < lines.length) {
        const m = /^(\s*)[-*] (.*)$/.exec(lines[i]);
        if (!m) break;
        const d = Math.floor(m[1].length / 2);
        while (stack.length > 1 && stack[stack.length - 1].depth >= d) stack.pop();
        const item = { text: <span>{inline(m[2])}</span>, items: [] as ListItem[] };
        stack[stack.length - 1].items.push(item);
        stack.push({ depth: d, items: item.items });
        i++;
      }
      void root;
      const clean = (xs: ListItem[]): ListItem[] => xs.map((x) => typeof x === "string" ? x : (x.items && x.items.length ? { text: x.text, items: clean(x.items as ListItem[]) } : { text: x.text }));
      blocks.push(<BulletList key={k++} items={clean(top)} />);
      continue;
    }
    const hm = /^#{3,6} (.*)$/.exec(l);
    if (hm) { blocks.push(<Text key={k++}><strong>{inline(hm[1])}</strong></Text>); i++; continue; }
    blocks.push(<Text key={k++}>{inline(l)}</Text>);
    i++;
  }
  return <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>{blocks}</div>;
}

export default function JournalPage() {
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(DATA.entries[0][0]);
  const list = useMemo(() => {
    const s = q.trim().toLowerCase();
    return s ? DATA.entries.filter((e) => (e[1] + " " + (e[2] || "")).toLowerCase().includes(s)) : DATA.entries;
  }, [q]);
  const cur = DATA.entries.find((e) => e[0] === sel) || DATA.entries[0];
  const idx = DATA.entries.indexOf(cur);
  const nFull = DATA.entries.filter((e) => e.length === 3).length;
  const opts = (list.some((e) => e[0] === cur[0]) ? list : [cur, ...list]).map((e) => ({ value: e[0], label: (e[1].length > 110 ? e[1].slice(0, 108) + "…" : e[1]) + (e.length === 3 ? "" : "  (heading only)") }));
  const [head, ...rows] = DATA.threads;
  return (
    <Page title="AXIOM ZERO · Research Journal" width="wide" summary={`The AXIOM ZERO append-only research journal: one entry per research cycle, with epistemic sections, self-evaluations, and correction notes, shown exactly as written in journal.md. Last updated ${DATA.updated}.`} sources={["journal.md (AXIOM ZERO workspace)"]}>
      <Section heading="Open threads" collapsible defaultOpen>
        <Text>{inline(DATA.threadsIntro)}</Text>
        <Table columns={head} rows={rows.map((r) => r.map((c) => <span>{inline(c)}</span>))} />
      </Section>
      <Section heading="Entries" caption={`${DATA.entries.length} sections, newest first. Full text embedded for the ${nFull} most recent; older ones show their heading only (full text in journal.md).`}>
        <Grid columns={2} plain>
          <Input label="Search titles and embedded text" value={q} onChange={setQ} placeholder="e.g. E035, PGLS, Correction" />
          <Select label={`Entry (${list.length} shown)`} value={cur[0]} options={opts} onChange={(v) => setSel(v)} />
        </Grid>
        <div style={{ display: "flex", gap: 8 }}>
          <Button label="← Newer" disabled={idx <= 0} onClick={() => setSel(DATA.entries[idx - 1][0])} />
          <Button label="Older →" disabled={idx >= DATA.entries.length - 1} onClick={() => setSel(DATA.entries[idx + 1][0])} />
        </div>
      </Section>
      <Section heading={cur[1]}>
        {cur.length === 3 ? <Body text={cur[2]} /> : <Callout lead="Full text not embedded" tone="info">{`This Page holds only the heading of this section because of the Page size limit. Its full text is in journal.md under the heading "### ${cur[1]}".`}</Callout>}
      </Section>
    </Page>
  );
}

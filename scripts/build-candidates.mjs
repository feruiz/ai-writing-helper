// Copydesk pilot: builds the style guides of the pilot (columnist, technical, explainer, fan...)
// from the app's presets plus Felipe Ruiz's settings, and puts the Copydesk's central writing
// rules at the top of every guide, so each style inherits them. See docs/copydesk/.
//
//   node scripts/build-candidates.mjs <out dir> [ids] [--examples] [--rules=<file>] [--trechos=<dir>]
//
// ids: comma-separated, default columnist,newsletter,technical,explainer.
// --examples: adds the reference excerpts in <trechos>/<id>.json as the guide's examples. They are
//   excerpts from other writers and stay out of this repository; the default folder is
//   referencias/trechos, relative to where the script runs (the pilot folder).
// --rules: the central rules; the "## As regras" section goes into every guide.
//   Default: docs/copydesk/antigo/Regras de escrita.md in this repository.

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { PRESETS } from "../js/data.js";
import { normalize } from "../js/state.js";
import { buildGuide, warnings } from "../js/guide.js";
import { leftOut, MAX } from "../js/fields.js";

const args = process.argv.slice(2);
const flag = (name) => args.find((a) => a.startsWith(`--${name}=`))?.slice(name.length + 3);
const [out, idList] = args.filter((a) => !a.startsWith("--"));
if (!out) {
  console.error("Usage: node scripts/build-candidates.mjs <out dir> [ids] [--examples] [--rules=<file>] [--trechos=<dir>]");
  process.exit(2);
}
const rulesFile = flag("rules") ? resolve(flag("rules")) : fileURLToPath(new URL("../docs/copydesk/antigo/Regras de escrita.md", import.meta.url));
const trechosDir = resolve(flag("trechos") || "referencias/trechos");
mkdirSync(out, { recursive: true });

const shared = {
  name: "Felipe Ruiz",
  article: "none",
  about: "Felipe Ruiz's personal site: articles about product, engineering, security and AI, and case studies of products he founded, built or led, with their numbers and decisions.",
  reader: "Tech leads, founders, hiring managers and product people deciding whether to hire, partner with or learn from him.",
  beliefs: [
    "AI made writing code cheap; it didn't make reliable code cheap.",
    "Test the business model before building the software.",
    "Start with the person it's for, then ask whether it works.",
    "The solution that works isn't always the most sophisticated one.",
  ].join("\n"),
  opening: "Opens with a concrete fact, number or situation from the story, never with a question or a claim about the world in general.",
  closing: "Closes with what changed or what was learned, in one or two sentences, without summing up the text.",
  // The app keeps at most 6 lines and 600 characters here and drops the rest without a warning,
  // so the rules shared by every style come from docs/Regras de escrita.md instead (see centralRules).
  never: [
    "open with a rhetorical question",
    "announce a result before giving it (\"The result?\")",
    "dress up a result with adjectives; the number says it",
    "end a paragraph by restating it",
    "invent a fact, number or name that isn't in the source",
  ].join("\n"),
  pairs: ["people, not users", "built, not leveraged", "team, not resources"].join("\n"),
  speaker: "i",
  address: "you",
  hiddenSituations: ["goodNews", "badNews", "reply"],
  customSituations: [
    { id: "custom-article", name: "Article", when: "a blog article: career, opinions, how I work", shift: { formality: 1, humor: 1 } },
    { id: "custom-case", name: "Case study", when: "a case study: a product, its context, the decisions and the numbers", shift: { technicality: 1, humor: -1 } },
  ],
  situation: "custom-article",
};

// Not a preset on the site: a teacher who explains how something works to someone who wants to learn.
const EXPLAINER = { id: "explainer", state: { essence: "Felipe Ruiz explains how things work to someone who wants to learn: one idea at a time, each step before the one that depends on it, and a concrete example for every general point.", role: "mentor", axes: { formality: 3, humor: 2, attitude: 2, energy: 3, style: 2, technicality: 2, certainty: 3 }, sentenceLength: "medium", exclamation: "never" } };

// A fan who writes for other fans; not a preset on the site either.
const FAN = { id: "fan", state: { essence: "Felipe Ruiz writes like a fan who knows the industry from the inside: close to the reader, with energy, opinions and fan comparisons, telling behind-the-scenes stories with real facts, never hype.", role: "peer", axes: { formality: 4, humor: 4, attitude: 4, energy: 4, style: 3, technicality: 2, certainty: 4 }, sentenceLength: "medium", exclamation: "one" } };
const OWN = { explainer: EXPLAINER, fan: FAN };

// What each reference style does, from the research in referencias/ (21/11/2026).
const ESSENCE = {
  columnist: "Felipe Ruiz writes like a columnist: takes a clear position, opens with a scene, a fact or a paradox, tells numbers as a story and keeps irony dry.",
  technical: "Felipe Ruiz writes like an engineer documenting a decision: states the problem, shows the numbers with the arithmetic done in the text, says what each choice costs, and defines a term only when the argument depends on it.",
};

// Reference excerpts picked from the research, as the guide's examples (--examples).
const withExamples = process.argv.includes("--examples");
const examplesOf = (id) => {
  const file = `${trechosDir}/${id}.json`;
  if (!withExamples || !existsSync(file)) return [];
  return JSON.parse(readFileSync(file, "utf8")).map((e) => ({ text: e.text, situation: e.situation, lang: "en", source: "pasted", note: `${e.author}, ${e.work}` }));
};

// Every guide inherits the central writing rules: the "## As regras" section of the rules file
// goes, as it is, right after the essence. Change the rules there and run this script again.
const central = readFileSync(rulesFile, "utf8");
const rulesMatch = central.match(/\n## As regras\n([\s\S]*?)(?=\n## |\s*$)/);
if (!rulesMatch) throw new Error(`${rulesFile} has no "## As regras" section`);
const centralRules = [
  "## Central rules",
  "",
  "These rules come from `docs/Regras de escrita.md`, the Copydesk's central writing guide, and apply to every style. They are in Portuguese; follow them when writing in any language. Where this guide says otherwise, these rules win.",
  "",
  rulesMatch[1].trim(),
  "",
].join("\n");

// The author asked for no sentence-length line in the columnist guide (02/12/2026): the lyrical
// "vary sentence length a lot" line goes, whatever its wording.
const inherit = (guide) => {
  const g = guide.replace(/^- Vary sentence length a lot\b.*\n/m, "");
  const at = g.indexOf("\n## ");
  if (at < 0) throw new Error("guide has no sections");
  return `${g.slice(0, at).trimEnd()}\n\n${centralRules}${g.slice(at)}`;
};

const lost = leftOut(shared.never, MAX.never);
if (lost.dropped || lost.cut) console.warn(`never: ${lost.dropped} line(s) left out and ${lost.cut} cut by the app; put shared rules in the rules file instead.`);

for (const id of (idList || "columnist,newsletter,technical,explainer").split(",")) {
  const p = OWN[id] || PRESETS.find((x) => x.id === id);
  const essence = withExamples ? p.state.essence || ESSENCE[id] || "" : p.state.essence || "";
  const state = normalize({ ...p.state, ...shared, essence, speaker: "i", address: "you", emoji: "never", examples: examplesOf(id) });
  writeFileSync(`${out}/${id}.json`, JSON.stringify(state, null, 2));
  writeFileSync(`${out}/${id}-guide-en.md`, inherit(buildGuide(state, "en")));
  console.log(id, JSON.stringify(state.axes), state.role, state.sentenceLength, state.exclamation, state.emoji, "| warnings:", warnings(state).map((w) => w.text || w).join(" / ") || "none");
}

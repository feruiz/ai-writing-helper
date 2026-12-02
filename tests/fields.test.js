// List fields lose lines on the way to the guide; the page has to be able to say how many.
// And a lyrical guide still asks for varied sentences, but not for fragments written for effect.

import { test } from "node:test";
import assert from "node:assert/strict";
import { leftOut, LINE, MAX } from "../js/fields.js";
import { buildGuide } from "../js/guide.js";
import { normalize } from "../js/state.js";
import { PRESETS } from "../js/data.js";

test("leftOut counts the lines past the limit and the lines cut short", () => {
  assert.deepEqual(leftOut("", MAX.never), { dropped: 0, cut: 0 });
  assert.deepEqual(leftOut("a\n\n  b  \nc", 2), { dropped: 1, cut: 0 });
  assert.deepEqual(leftOut(`${"x".repeat(LINE + 1)}\nshort`, MAX.never), { dropped: 0, cut: 1 });
  const many = Array.from({ length: MAX.never + 3 }, (_, i) => `rule ${i}`).join("\n");
  assert.deepEqual(leftOut(many, MAX.never), { dropped: 3, cut: 0 });
});

test("only the lines within the limit count as cut", () => {
  const text = [...Array.from({ length: MAX.never }, () => "ok"), "y".repeat(LINE + 10)].join("\n");
  assert.deepEqual(leftOut(text, MAX.never), { dropped: 1, cut: 0 });
});

test("a lyrical guide asks for varied sentences without fragments for effect", () => {
  const columnist = PRESETS.find((p) => p.id === "columnist");
  assert.ok(columnist.state.axes.style >= 4, "the columnist preset is the lyrical case");
  const guide = buildGuide(normalize(columnist.state), "en");
  assert.doesNotMatch(guide, /short sentences against long ones/);
  assert.match(guide, /no fragments for effect/);
});

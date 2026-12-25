import test from "node:test";
import assert from "node:assert/strict";

import { clearPromptSelections, countPromptSelectionsByCategory, editPromptSelection, materializePromptPayload, normalizePromptSelectorState, resolvePromptSelections, setPromptWeight, togglePromptSelection } from "../js/lib/prompt_selector_model.js";

test("selected prompt edits round-trip without writing into the library or another selector", () => {
	const a = Object.freeze({ id: "a", title: "蓝天", text: "blue sky" });
	const b = { id: "b", title: "日落", text: "sunset" };
	const original = { separator: " | ", selections: [{ entryId: "b", weight: 1 }, { entryId: "a", weight: 1 }] };
	const edited = editPromptSelection(original, a, { title: "晚霞", text: "sunset sky", weight: 1.35 });
	const saved = normalizePromptSelectorState(JSON.parse(JSON.stringify(edited)));
	assert.equal(resolvePromptSelections(saved, new Map([["a", a]]))[1].entry.title, "晚霞");
	assert.equal(materializePromptPayload(original, [a,b]).selections[1].text, "blue sky");
	assert.deepEqual(materializePromptPayload(saved, [a,b]), { version: 1, separator: " | ", selections: [
		{ entryId: "b", text: "sunset", weight: 1 }, { entryId: "a", text: "sunset sky", weight: 1.35 },
	] });
	assert.equal(materializePromptPayload(saved, [b]).selections[1].text, undefined);
	assert.deepEqual(togglePromptSelection(saved, "a", false).selections, [{ entryId: "b", weight: 1 }]);
	const reset = editPromptSelection(saved, a, { ...a, weight: 1 });
	assert.deepEqual(reset, normalizePromptSelectorState(original));
	assert.equal(materializePromptPayload(reset, [{ ...a, text: "new" }]).selections[1].text, "new");
});

test("prompt selector supports cross-category selection and node-local order", () => {
	let state = normalizePromptSelectorState(null);
	state = togglePromptSelection(state, "appearance:red", true);
	state = togglePromptSelection(state, "pose:standing", true);
	assert.deepEqual(state.selections.map((item) => item.entryId), ["appearance:red", "pose:standing"]);
});

test("weights normalize and missing entries stay explicit", () => {
	let state = normalizePromptSelectorState({ selections: [{ entryId: "a", weight: 99 }, { entryId: "a", weight: 1 }] });
	assert.deepEqual(state.selections, [{ entryId: "a", weight: 20 }]);
	state = setPromptWeight(state, "a", 1.25);
	const resolved = resolvePromptSelections(state, []);
	assert.equal(resolved[0].missing, true);
	assert.deepEqual(materializePromptPayload(state, []).selections[0], { entryId: "a", weight: 1.25 });
});

test("materialized payload includes current library text rather than a node snapshot", () => {
	const state = { selections: [{ entryId: "a", weight: 1 }], separator: ", " };
	assert.equal(materializePromptPayload(state, [{ id: "a", text: "new text" }]).selections[0].text, "new text");
});

test("clear selection removes every node-local choice", () => {
	const state = clearPromptSelections({ selections: [
		{ entryId: "a", weight: 1.5 }, { entryId: "b", weight: 0.8 },
	], separator: " | " });
	assert.deepEqual(state, { version: 1, selections: [], separator: " | " });
});

test("category selection counts retain uncategorized entries and ignore missing entries", () => {
	const state = normalizePromptSelectorState({ selections: [
		{ entryId: "a", weight: 1 }, { entryId: "b", weight: 1 }, { entryId: "missing", weight: 1 },
	] });
	const counts = countPromptSelectionsByCategory(state, [
		{ id: "a", categoryId: "people" }, { id: "b", categoryId: null }, { id: "c", categoryId: "people" },
	]);
	assert.deepEqual([...counts], [["people", 1], [null, 1]]);
});

test("indexed selection uses direct lookups even for large libraries", () => {
	const state = { selections: [{entryId: "a", weight: 1}, {entryId: "missing", weight: 1}] };
	const index = new Map([["a", {id: "a", categoryId: "hair", text: "long hair"}]]);
	index[Symbol.iterator] = () => { throw new Error("unexpected full library traversal"); };
	assert.deepEqual([...countPromptSelectionsByCategory(state, index)], [["hair", 1]]);
	assert.deepEqual(materializePromptPayload(state, index).selections, [
		{entryId: "a", text: "long hair", weight: 1}, {entryId: "missing", weight: 1},
	]);
});

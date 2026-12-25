import test from "node:test";
import assert from "node:assert/strict";

import { calculateVirtualRange, mountVirtualList } from "../js/lib/virtual_list.js";

test("virtual range keeps DOM work bounded around the viewport", () => {
	assert.deepEqual(calculateVirtualRange({ count: 10000, rowHeight: 50, scrollTop: 25000, viewportHeight: 500, overscan: 4 }), { start: 496, end: 514 });
	assert.deepEqual(calculateVirtualRange({ count: 3, rowHeight: 50, scrollTop: 0, viewportHeight: 500, overscan: 4 }), { start: 0, end: 3 });
	assert.deepEqual(calculateVirtualRange({ count: 0, rowHeight: 50, scrollTop: 0, viewportHeight: 500 }), { start: 0, end: 0 });
});

test("responsive virtual rows retain the anchor, last partial row and original indices", (t) => {
	let width = 0;
	const element = () => ({
		classList: { add() {} }, style: {}, children: [], scrollTop: 0, clientHeight: 128,
		get clientWidth() { return width; }, addEventListener() {}, removeEventListener() {},
		append(child) { this.children.push(child); }, replaceChildren(...children) { this.children = children; },
	});
	const original = Object.getOwnPropertyDescriptor(globalThis, "document");
	t.after(() => { if (original) Object.defineProperty(globalThis, "document", original); else delete globalThis.document; });
	globalThis.document = { createElement: element };
	const host = element();
	const view = mountVirtualList(host, { minColumnWidth: 190, rowHeight: 64, gap: 5, overscan: 0, renderItem: (item, i) => [item, i] });
	const spacer = host.children[0];
	const items = Array.from({ length: 108139 }, (_, i) => i + 1);
	view.setItems(items);
	// The search toolbar mounts a detached list, then restores its saved scroll offset.
	width = 410; host.scrollTop = 6400; view.refresh();
	assert.equal(host.scrollTop, 6400);
	host.scrollTop = 0; view.refresh();
	assert.equal(spacer.style.height, `${54070 * 64}px`);
	assert.deepEqual(spacer.children[0].children, [[1, 0], [2, 1]]);
	host.scrollTop = 40000 * 64;
	width = 620; view.refresh();
	assert.equal(host.scrollTop, 26666 * 64);
	assert.deepEqual(spacer.children[0].children.at(-1), [80001, 80000]);
	host.scrollTop = 36045 * 64; view.refresh();
	assert.deepEqual(spacer.children.at(-1).children, [[108139, 108138]]);
	view.setItems([7, 9]);
	assert.equal(host.scrollTop, 0);
	assert.deepEqual(spacer.children[0].children, [[7, 0], [9, 1]]);
	view.setActive(false); assert.equal(spacer.children.length, 0);
	width = 180; view.setActive(true); assert.equal(spacer.children.length, 2);
	view.destroy();
});

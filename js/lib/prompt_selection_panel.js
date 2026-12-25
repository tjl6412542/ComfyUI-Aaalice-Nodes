/** Always-visible selection list. The node's selection is the only committed state. */
import { currentLocale, t } from "../i18n.js";
import { applyCategoryColor } from "./category_color.js";
import { promptLibraryStore } from "./library_store.js";
import { resolvePromptSelections } from "./prompt_selector_model.js";
import { button, el, iconButton } from "./ui.js";

function label(key, en, zh, tw) {
	const locale = currentLocale();
	return t(`aaalice.promptSelector.${key}`, locale === "zh" ? zh : locale === "zh-TW" ? tw : en);
}

function editor(item, original, commit, cancel) {
	const titleLabel = label("localTitle", "Display name", "中文名称", "中文名稱");
	const textLabel = label("localText", "Prompt text", "输出提示词", "輸出提示詞");
	const weightLabel = t("aaalice.promptSelector.weight", "Weight");
	const input = (tag, name, attrs) => el(tag, { className: "aa-ui-input", attrs: { "aria-label": name, placeholder: name, ...attrs } });
	const title = input("input", titleLabel, { type: "text", value: item.entry.title });
	const text = input("textarea", textLabel, { rows: 2, value: item.entry.text, required: true, spellcheck: false });
	const weight = input("input", weightLabel, { type: "number", min: 0, max: 20, step: 0.01, value: item.weight, required: true });
	const reset = button({ label: label("restoreEntry", "Reset", "还原", "還原"), variant: "ghost", size: "sm", onClick: () => {
		title.value = original.title; text.value = original.text; weight.value = 1; text.setCustomValidity("");
	} });
	const save = () => {
		text.setCustomValidity(text.value.trim() ? "" : textLabel);
		if (!text.reportValidity() || !weight.reportValidity()) return;
		commit({ title: title.value.trim() || original.title, text: text.value, weight: weight.valueAsNumber });
	};
	const box = el("div", { className: "aa-picked-editor", children: [
		el("div", { className: "aa-picked-fields", children: [title, el("label", { children: [weightLabel, weight] })] }), text,
		el("div", { className: "aa-picked-buttons", children: [
			el("small", null, label("nodeOnly", "This node only", "仅改本节点", "僅修改此節點")), reset,
			button({ label: t("aaalice.common.cancel", "Cancel"), variant: "ghost", size: "sm", onClick: cancel }),
			button({ label: t("aaalice.common.save", "Save"), size: "sm", onClick: save }),
		] }),
	] });
	box.addEventListener("keydown", event => {
		if (event.isComposing || event.keyCode === 229) return;
		if (event.key === "Escape") { event.preventDefault(); event.stopPropagation(); cancel(); }
		if (event.key === "Enter" && !event.shiftKey && event.target.tagName !== "BUTTON") {
			event.preventDefault(); event.stopPropagation(); save();
		}
	});
	queueMicrotask(() => { if (box.isConnected) text.focus({ preventScroll: true }); });
	return box;
}

export function createSelectionPanel({ remove, edit }) {
	const heading = label("picked", "Selected prompts", "已选提示词", "已選提示詞");
	const editLabel = label("editPicked", "Edit for this node", "编辑本节点的词条", "編輯此節點的詞條");
	const removeLabel = label("overviewRemove", "Deselect", "取消选择", "取消選擇");
	const count = el("b", { attrs: { "aria-live": "polite" } });
	const empty = el("span", "aa-picked-empty", label("pickedEmpty", "Select a prompt to add it here", "点选词条添加到这里", "點選詞條加到這裡"));
	const head = el("div", { className: "aa-picked-head", children: [el("strong", null, heading), count, empty] });
	const list = el("ol", { className: "aa-picked-list", attrs: { tabIndex: 0, "aria-label": heading } });
	const root = el("section", { className: "aa-picked", children: [head, list] });
	const rendered = new Map();
	let active = null, lastId = null;
	list.addEventListener("pointerenter", () => {
		if (!list.contains(document.activeElement) && !document.activeElement?.matches('input, textarea, select, [contenteditable="true"]')) list.focus({ preventScroll: true });
	});
	function reveal(row) {
		if (!row.isConnected) return;
		const top = row.offsetTop, bottom = top + row.offsetHeight;
		if (top < list.scrollTop || row.offsetHeight > list.clientHeight) list.scrollTop = top;
		else if (bottom > list.scrollTop + list.clientHeight) list.scrollTop = bottom - list.clientHeight;
	}
	function renderRow(record) {
		const { item, row } = record;
		const name = item.entry?.title || item.entry?.text || t("aaalice.promptSelector.missing", "Missing library entry");
		const category = item.entry && promptLibraryStore.category(item.entry.categoryId);
		const modified = Boolean(item.localText || item.localTitle);
		row.className = `aa-picked-row${modified ? " is-local" : ""}${item.missing ? " is-missing" : ""}`;
		row.style.removeProperty("--aa-category-color");
		applyCategoryColor(row, category);
		const start = () => {
			if (active && active !== record) { reveal(active.row); active.row.querySelector("textarea")?.focus({ preventScroll: true }); return; }
			const original = promptLibraryStore.index.entryById.get(item.entryId);
			if (!original) return;
			const finish = () => {
				active = null; renderRow(record); reveal(row);
				row.querySelector(".aa-picked-text")?.focus({ preventScroll: true });
			};
			active = record;
			row.classList.add("is-editing");
			row.replaceChildren(editor(item, original, values => { finish(); edit(original, values); }, finish));
			reveal(row);
		};
		const text = item.entry?.text ?? item.entryId;
		const weight = `×${item.weight}`;
		const title = [name, text !== name && text, weight, category?.name, !item.missing && editLabel].filter(Boolean).join(" · ");
		const caption = el("strong", null, name);
		if (item.weight !== 1) caption.append(el("span", "aa-picked-weight", weight));
		const pair = el("button", { className: "aa-picked-text", attrs: { type: "button", disabled: item.missing, title, "aria-label": title }, children: [caption] });
		if (text !== name) pair.append(el("span", null, text));
		pair.addEventListener("click", start);
		row.replaceChildren(pair,
			iconButton({ label: `${removeLabel} · ${name}`, iconName: "close", variant: "ghost", onClick: () => remove(item.entryId) }));
	}
	function update(state) {
		const entries = promptLibraryStore.index.entryById;
		const items = resolvePromptSelections(state, entries);
		const ids = new Set(items.map(item => item.entryId));
		for (const [id, record] of rendered) if (!ids.has(id)) {
			if (record === active) active = null;
			record.row.remove(); rendered.delete(id);
		}
		count.textContent = String(items.length);
		empty.hidden = Boolean(items.length); list.hidden = !items.length;
		const tail = items.at(-1)?.entryId;
		const appended = tail && !rendered.has(tail) && tail !== lastId;
		lastId = tail;
		items.forEach((item, index) => {
			const record = rendered.get(item.entryId) || { row: el("li") };
			const old = record.item;
			const changed = !old || record.entries !== entries || old.weight !== item.weight || old.localText !== item.localText || old.localTitle !== item.localTitle;
			Object.assign(record, { item, entries });
			rendered.set(item.entryId, record);
			if (record === active && (item.missing || old?.localText !== item.localText || old?.localTitle !== item.localTitle || old?.weight !== item.weight)) active = null;
			if (changed && record !== active) renderRow(record);
			if (list.children[index] !== record.row) list.insertBefore(record.row, list.children[index] ?? null);
		});
		if (appended && !active) queueMicrotask(() => { if (list.isConnected && tail === lastId && !active) list.scrollTop = list.scrollHeight; });
	}
	return { root, update };
}

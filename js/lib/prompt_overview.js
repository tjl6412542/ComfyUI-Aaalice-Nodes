/** The current selection in output order, independent of the library filters. */
import { app } from "../../../scripts/app.js";
import { currentLocale, t } from "../i18n.js";
import { applyCategoryColor } from "./category_color.js";
import { promptLibraryStore } from "./library_store.js";
import { copyEntryPromptText, flashCopied } from "./prompt_copy.js";
import { resolvePromptSelections } from "./prompt_selector_model.js";
import { button, createDialog, el, emptyState, iconButton } from "./ui.js";

export const selectionOverview = new WeakMap();

// Comfy caches /i18n until restart. Keep the new actions readable on a hot refresh.
function label(key, en, zh, tw) {
	const locale = currentLocale();
	return t(`aaalice.promptSelector.${key}`, locale === "zh" ? zh : locale === "zh-TW" ? tw : en);
}

export function overviewButton(node, controls) {
	const title = label("overview", "Overview", "已选总览", "已選總覽");
	const trigger = button({
		label: title, title, ariaLabel: title, size: "sm", variant: "ghost", iconName: "layoutGrid",
		className: "aa-prompt-overview-trigger",
		onClick: () => {
			if (selectionOverview.has(node)) return;
			controls.beforeOpen();
			openOverview(node, controls, trigger, title);
		},
	});
	trigger.setAttribute("aria-haspopup", "dialog");
	return trigger;
}

function openOverview(node, { read, remove }, trigger, title) {
	const placeholder = label("overviewSearch", "Search titles, prompts or categories", "搜索中文、英文或分类", "搜尋中文、英文或分類");
	const search = el("input", { className: "aa-ui-input aa-ui-search-input", attrs: { type: "search", placeholder, "aria-label": placeholder } });
	const count = el("span", { className: "aa-overview-count", attrs: { role: "status" } });
	const grid = el("ol", "aa-overview-grid");
	const body = el("div", { className: "aa-overview-body", children: [grid] });
	const footer = el("div");
	const copyLabel = label("overviewCopy", "Copy all selected", "复制全部已选词", "複製全部已選詞");
	const removeLabel = label("overviewRemove", "Deselect", "取消选择", "取消選擇");
	const hint = label("overviewOrder", "Output order · excludes prefix", "按输出顺序排列，不含前缀", "依輸出順序排列，不含前綴");
	let rows = [], output = "";
	const copy = button({ label: copyLabel, iconName: "copy", variant: "secondary", onClick: async () => {
		if (await copyEntryPromptText({ text: output, title: copyLabel, app,
			copiedLabel: t("aaalice.promptSelector.entryCopied", "Copied"),
			failedLabel: t("aaalice.promptSelector.copyFailedDetail", "The clipboard rejected the copy operation.") })) flashCopied(copy);
	} });
	const dialog = createDialog({ title, body, footer, size: "lg", className: "aa-prompt-overview", confirmOnEnter: false,
		returnFocus: trigger, initialFocus: search, onClose: () => selectionOverview.delete(node) });
	dialog.header.append(count, search);
	footer.append(el("span", "aa-overview-hint", hint), copy,
		button({ label: t("aaalice.common.close", "Close"), onClick: () => dialog.close() }));

	function draw() {
		const query = search.value.trim().toLowerCase().replaceAll("_", " ");
		const visible = query ? rows.filter(row => row.key.includes(query)) : rows;
		count.textContent = query ? `${visible.length} / ${rows.length}` : String(rows.length);
		const scroll = body.scrollTop;
		const fragment = document.createDocumentFragment();
		if (!visible.length) fragment.append(emptyState({ iconName: "listTodo", description: rows.length
			? t("aaalice.promptSelector.noResults", "No matching entries.") : t("aaalice.promptSelector.emptySelected", "No prompts selected.") }));
		for (const [index, row] of visible.entries()) {
			const removeAction = iconButton({ iconName: "close", label: `${removeLabel} · ${row.title}`, variant: "ghost",
				onClick: () => {
					remove(row.entryId);
					const buttons = grid.querySelectorAll("button");
					(buttons[Math.min(index, buttons.length - 1)] || search).focus({ preventScroll: true });
				} });
			const card = el("li", { className: `aa-overview-card${row.missing ? " is-missing" : ""}`, children: [
				el("span", "aa-overview-index", String(row.number).padStart(2, "0")),
				el("div", { className: "aa-overview-pair", children: [
					el("strong", null, row.title), el("span", null, row.text),
					el("div", { className: "aa-overview-meta", children: [el("span", null, row.categoryName),
						el("b", { className: row.weight !== 1 ? "is-weighted" : "", text: `×${row.weight}` })] }),
				] }), removeAction,
			] });
			fragment.append(applyCategoryColor(card, row.category));
		}
		grid.replaceChildren(fragment);
		body.scrollTop = scroll;
	}
	function update(state) {
		rows = resolvePromptSelections(state, promptLibraryStore.index.entryById).map((item, index) => {
			const entry = item.entry;
			const category = entry && promptLibraryStore.category(entry.categoryId);
			const categoryName = category ? promptLibraryStore.categoryPath(category.id) : t("aaalice.promptSelector.uncategorized", "Uncategorized");
			const title = entry?.title || entry?.text || t("aaalice.promptSelector.missing", "Missing library entry");
			const text = entry?.text ?? item.entryId;
			return { ...item, number: index + 1, title, text, category, categoryName,
				key: `${title}\n${text}\n${categoryName}`.toLowerCase().replaceAll("_", " ") };
		});
		copy.disabled = !rows.length || rows.some(row => row.missing);
		output = copy.disabled ? "" : rows.map(row => row.weight === 1 ? row.text : `(${row.text}:${row.weight})`).join(state.separator);
		draw();
	}
	search.addEventListener("input", () => { body.scrollTop = 0; draw(); });
	selectionOverview.set(node, { update, close: dialog.close });
	update(read());
}

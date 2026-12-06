/**
 * Render a short frontmatter string as inline HTML.
 * Supports `code`, **bold** and *italic*. Everything else is escaped.
 */
export function inline(text: string): string {
	return text
		.replace(/&/g, '&amp;')
		.replace(/</g, '&lt;')
		.replace(/>/g, '&gt;')
		.replace(/`([^`]+)`/g, '<code>$1</code>')
		.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
		.replace(/\*([^*]+)\*/g, '<em>$1</em>');
}

/** Course slug for a page id like "grammar/tenses". */
export function courseSlug(id: string): string {
	return id.split('/')[0] ?? '';
}

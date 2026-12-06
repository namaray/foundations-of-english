import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { syllabus } from './syllabus.mjs';

type Entry = App.Locals['starlightRoute']['sidebar'][number];
type Link = Extract<Entry, { type: 'link' }>;

const courses = syllabus.flatMap((area) => area.courses);

function links(entries: Entry[]): Link[] {
	return entries.flatMap((e) => (e.type === 'link' ? [e] : links(e.entries)));
}

/**
 * Show one course at a time: on a course page the sidebar holds only that
 * course (plus a link back to all courses), and Previous/Next never leave it.
 */
export const onRequest = defineRouteMiddleware((context) => {
	const route = context.locals.starlightRoute;
	const slug = route.id.split('/')[0];
	const course = courses.find((c) => c.slug === slug);
	if (!course) return;

	const group = route.sidebar.find((e) => e.type === 'group' && e.label === course.title);
	if (!group || group.type !== 'group') return;

	const back: Link = {
		type: 'link',
		label: '← All courses',
		href: '/',
		isCurrent: false,
		badge: undefined,
		attrs: { class: 'all-courses-link' },
	};
	route.sidebar = [back, { ...group, collapsed: false }];

	const pages = links(group.entries);
	const i = pages.findIndex((l) => l.isCurrent);
	if (i !== -1) {
		route.pagination = { prev: pages[i - 1], next: pages[i + 1] };
	}
});

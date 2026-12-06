// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { syllabus } from './src/syllabus.mjs';

const REPO = 'https://github.com/namaray/foundations-of-english';

// Build the sidebar from the course map: one group per area, one collapsible
// sub-group per course, with every note in the course folder listed automatically.
const sidebar = syllabus.map((area) =>
	area.courses.length === 1
		? {
				label: area.label,
				collapsed: true,
				items: [{ autogenerate: { directory: area.courses[0].slug } }],
			}
		: {
				label: area.label,
				// Starlight opens the group that contains the current page,
				// so only the course you're in is expanded.
				collapsed: true,
				items: area.courses.map((course) => ({
					label: course.title,
					collapsed: true,
					items: [{ autogenerate: { directory: course.slug } }],
				})),
			},
);

// https://astro.build/config
export default defineConfig({
	site: 'https://foundations-of-english.vercel.app',
	integrations: [
		starlight({
			title: 'Foundations of English by Namare',
			description:
				'Notes on English grammar, vocabulary, reading, writing and literature, from the basics to exam level.',
			social: [{ icon: 'github', label: 'GitHub', href: REPO }],
			editLink: { baseUrl: `${REPO}/edit/main/` },
			lastUpdated: true,
			customCss: [
				'@fontsource-variable/atkinson-hyperlegible-next',
				'@fontsource-variable/jetbrains-mono',
				'./src/styles/custom.css',
			],
			components: {
				ThemeProvider: './src/components/ThemeProvider.astro',
				PageTitle: './src/components/PageTitle.astro',
				Pagination: './src/components/Pagination.astro',
			},
			sidebar,
		}),
	],
});

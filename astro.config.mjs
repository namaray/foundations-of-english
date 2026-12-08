// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import { syllabus } from './src/syllabus.mjs';

const REPO = 'https://github.com/namaray/foundations-of-english';

// One sidebar group per course, with every note in the course folder listed
// automatically. src/routeData.ts then trims the sidebar on each page down to
// the course that page belongs to, so you only ever see one course at a time.
const sidebar = syllabus
	.flatMap((area) => area.courses)
	.map((course) => ({
		label: course.title,
		items: [{ autogenerate: { directory: course.slug } }],
	}));

// https://astro.build/config
export default defineConfig({
	site: 'https://foundations-of-english.vercel.app',
	markdown: {
		remarkPlugins: [remarkMath],
		rehypePlugins: [rehypeKatex],
	},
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
				'katex/dist/katex.min.css',
				'./src/styles/custom.css',
			],
			components: {
				ThemeProvider: './src/components/ThemeProvider.astro',
				Pagination: './src/components/Pagination.astro',
			},
			sidebar,
			routeMiddleware: './src/routeData.ts',
		}),
	],
});

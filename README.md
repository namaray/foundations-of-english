# Foundations of English by Namare

Notes on English grammar, vocabulary, reading, writing and literature, from the basics to exam level.

Live site: https://foundations-of-english.vercel.app

Built with [Astro Starlight](https://starlight.astro.build), using the same template as [Foundations of CSE](https://github.com/namaray/foundations-of-cse).

## Run locally

```bash
npm install
npm run dev
```

## Adding notes

- Each course is a folder in `src/content/docs/<course>/`. Its `index.mdx` is the course overview, which lists the notes in the folder automatically.
- Add a topic note as a new `.md` file in that folder. It appears in the sidebar automatically; set `sidebar.order` in its frontmatter to control position.
- Start each note with an `:::tip[In short]` box, explain the topic in paragraphs with key terms in bold, and end with a `## Revision` section (key-terms table, summary tables, test-yourself questions in `<details>`). See `src/content/docs/research-methodology/` for examples.
- The course list lives in `src/syllabus.mjs`. It drives the course cards on the home page and the sidebar; `src/routeData.ts` limits the sidebar to the current course.

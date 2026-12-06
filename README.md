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

- Each course is a folder in `src/content/docs/<course>/`. Its `index.md` is the course overview.
- Add a topic note as a new `.md` file in that folder. It appears in the sidebar automatically; set `sidebar.order` in its frontmatter to control position.
- Give a note `lesson:` frontmatter (module, outcomes, keyIdea) to get the lesson header, the "Mark as done" footer and a place on the course roadmap. See `src/content/docs/parts-of-speech/` for an example.
- The course list and sidebar groups live in `src/syllabus.mjs`.

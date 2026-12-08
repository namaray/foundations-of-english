// The course map for the whole site.
// Each course is a folder under src/content/docs/<slug>/.
// Add a topic note by creating a new .md/.mdx file inside that folder;
// it appears in the sidebar automatically.

export const syllabus = [
	{
		label: 'Grammar',
		courses: [
			{ slug: 'parts-of-speech', title: 'Parts of Speech' },
			{ slug: 'tenses-and-verbs', title: 'Tenses & Verb Forms' },
			{ slug: 'sentence-structure', title: 'Sentence Structure' },
			{ slug: 'transformation', title: 'Voice, Narration & Transformation' },
		],
	},
	{
		label: 'Vocabulary & Usage',
		courses: [
			{ slug: 'word-building', title: 'Word Building' },
			{ slug: 'idioms-and-phrases', title: 'Idioms & Phrases' },
			{ slug: 'correct-usage', title: 'Correct Usage & Common Errors' },
		],
	},
	{
		label: 'Reading',
		courses: [{ slug: 'reading-comprehension', title: 'Reading Comprehension' }],
	},
	{
		label: 'Writing',
		courses: [
			{ slug: 'punctuation', title: 'Punctuation & Mechanics' },
			{ slug: 'paragraphs-and-essays', title: 'Paragraphs & Essays' },
			{ slug: 'letters-and-reports', title: 'Letters, Emails & Reports' },
		],
	},
	{
		label: 'Speaking & Listening',
		courses: [{ slug: 'pronunciation', title: 'Pronunciation & Phonetics' }],
	},
	{
		label: 'Literature',
		courses: [
			{ slug: 'literary-terms', title: 'Literary Terms & Devices' },
			{ slug: 'history-of-english-literature', title: 'History of English Literature' },
		],
	},
	{
		label: 'Research',
		courses: [{ slug: 'research-methodology', title: 'Research Methodology' }],
	},
	{
		label: 'Statistics',
		courses: [{ slug: 'statistics', title: 'Statistics' }],
	},
	{
		label: 'Exam & Interview Prep',
		courses: [{ slug: 'exam-prep', title: 'Exam & Interview Prep' }],
	},
];

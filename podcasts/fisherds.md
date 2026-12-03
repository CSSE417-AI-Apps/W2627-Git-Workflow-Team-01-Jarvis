# Podcast proposals: fisherds

Two Rose-Hulman podcasts our team could use for Lab 1.

## 1. RosePod: Classes to Careers

- **Link:** [Rose-Hulman show page](https://www.rose-hulman.edu/admissions-and-aid/podcasts/rosepod-classes-to-careers.html) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/rosepod-classes-to-careers/id1721166667)
- **RSS feed:** `https://feeds.redcircle.com/70f04cc6-5e27-474a-b9db-66b8a2b5bfa1`
- **Why search it:** Interviews with Rose faculty, staff and alumni about how a STEM degree leads to a career. Topics include internships at Rose-Hulman Ventures, the innovation centers, Career Services, undergraduate research, athletics and women in STEM. These answer questions a prospective or current student would really ask, like "How do I find research as an undergrad?" or "What does Career Services do?"
- **Transcripts:** Audio only, as far as I found. The RSS feed has no `<podcast:transcript>` tags, and the show page doesn't link any transcripts. We would download the MP3s from the RSS feed and transcribe them ourselves, for example with Whisper.
- **Episodes:** 10 in the feed, counting a trailer, published Dec 2023 to May 2024. Each runs about 25–35 minutes.

## 2. Story@Rose

- **Link:** [Rose-Hulman show page](https://www.rose-hulman.edu/storyatrose) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/story-rose/id1744990503) · [YouTube channel](https://www.youtube.com/@storyatrose)
- **RSS feed:** `https://anchor.fm/s/f5d67838/podcast/rss`
- **Why search it:** Rose students tell personal stories about their path to STEM, mentors, family support and overcoming failure. This would make a good contrast with RosePod: it's first-person and narrative instead of informational. Questions like "What did students say about dealing with failure?" would test whether retrieval can handle story-shaped content.
- **Transcripts:** No transcripts in the RSS feed. Three episodes are on YouTube with **auto-generated English captions** (`.vtt` / `.srt`, downloadable with `yt-dlp --write-auto-subs`). Auto-captions have no punctuation or speaker labels and will have some errors. The fourth episode ("The Pathway to STEM") isn't on the channel, so we would have to transcribe it from audio.
- **Episodes:** 4, published May 2024 to Aug 2025. Each runs about 15–25 minutes.

## Notes

- Both shows are small: 14 episodes, about 5.3 hours of audio in all. That's easy to transcribe and index, but a small corpus to search.
- Checked on 2026-12-03: both RSS feeds load, the episode counts come from the feeds, and the YouTube caption tracks were confirmed with `yt-dlp --list-subs`.

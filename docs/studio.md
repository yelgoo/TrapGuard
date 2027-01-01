# Studio

For a group, open **Compare team votes** before choosing an answer. Tally A, B and C without names on one device. Choose a response to reveal the explanation. The printout includes the counts when the panel is open. Close the panel to omit them or clear counts to erase them.
Open studio.html directly or build with `docker build -t trapguard .` and run
`docker run --rm -p 127.0.0.1:8080:80 trapguard`. Visit /studio.html on port 8080.
Append ?lang=de for German. Custom text stays in its original language.

Choose a response to get a per-attempt score and explanation. Print to PDF using the browser.
Disable browser print headers to omit the local path. Use fictional information only.
Expand the editor to write a scenario. Export before navigating or changing languages.
The JSON is the answer key. Share it with facilitators only.

Each file holds one scenario, up to 64 KiB. Use three answers, a zero-based best index
and plain nonempty strings of up to 800 UTF-16 code units per field. Example:

```json
{"title":"Unexpected alert","prompt":"What should the team record first?","best":0,
"answers":[{"text":"Time and source","why":"They anchor the timeline."},
{"text":"A suspect","why":"Attribution is premature."},
{"text":"Nothing","why":"Missing evidence slows review."}]}
```

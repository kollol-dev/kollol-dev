# Kollol Chakraborty

**Senior Software Engineer · Applied AI & Semantic Web**

I’ve spent 10 years building software, from a live bus map for my university to a platform for researchers working with disaster data. These days I work on two related questions. How do you make data from different organisations usable together? And when software ranks or summarises that data, how can someone trace the result back to its sources?

[LinkedIn](https://www.linkedin.com/in/kollol-dev) · [Email](mailto:kollol.work@gmail.com)

## Engineering work

**Technovative Solutions · Senior Software Engineer · 2023–present**

I built a platform that brings historical disaster records and incoming geospatial data into one database. An upload can be as large as 500 MB, so I stream files to cloud storage and queue decompression separately. Python and GDAL handle the geospatial transformations. On the other side of the pipeline, I connected the database to a virtual knowledge graph and built a query builder so researchers can explore relationships without writing SPARQL by hand.

For Climate-Adapt4EOSC, I lead development of a pipeline that brings climate data from different sources together. I presented that work to our project partners at the Manchester General Assembly. [Project field report](https://technovativesolutions.co.uk/blog/news-8/climate-adapt4eosc-4th-general-assembly-manchester-159)

**Dorik · Software Engineer · 2022–2023**

I built the parts of a website builder that publishers use after their site goes live, including RSS feeds, sitemaps, membership management and client billing. Behind those features I worked on Node.js and MongoDB APIs and introduced Elasticsearch, cutting search query time by 30–35%.

**Earlier work · Appifylab and Syntaxive · 2019–2022**

At Appifylab I built APIs shared by mobile apps and websites. At Syntaxive I developed real-time chat with Socket.IO and tuned MySQL queries for web applications built with Nuxt and AdonisJS.

## Selected public projects

### CraftPeep

I built a local-first macOS reader for following technology and AI news. When several outlets cover one story, CraftPeep groups their reports, keeps each source visible and explains why the story ranks where it does. The reader works offline. I’m also developing optional model-generated summaries and daily briefings. Those integrations are implemented and still awaiting live-model validation. [Explore CraftPeep](https://github.com/kollol-dev/craftpeep)

### Interactive 3D portfolio

I paired a scroll-driven 3D scene with a portfolio you can read in plain HTML. As you move through the page, a character presents an object for each chapter. The scene, text and search all draw from the same content file, so editing a project updates every place it appears. Built with Next.js, TypeScript and React Three Fiber. [Explore the implementation](https://github.com/kollol-dev/portfolio)

### Leading University Bus Tracker

I built this live map so students could check where the university bus was. A Node.js server pushes location updates over Socket.IO, and a Google Maps view shows the vehicle moving without a page refresh. [Explore the bus tracker](https://github.com/kollol-dev/LUBusTracker)

<details>
<summary>GitHub activity</summary>

![Six-month contribution calendar and featured public repositories](./github-metrics.svg)

</details>

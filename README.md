# YouTube Link Extractor

A Python command-line tool that extracts YouTube video links from webpages, including regular hyperlinks and embedded videos.

## Overview

Finding YouTube videos on tutorial websites and other webpages can involve manually scrolling through pages and searching for links.

YouTube Link Extractor simplifies this process by automatically identifying and extracting YouTube URLs from a webpage.

It uses Requests to retrieve webpage content and BeautifulSoup to parse the HTML and locate YouTube links.

It can also recognise a YouTube video URL supplied directly by the user.

## Features

- **Hyperlink extraction:** Finds YouTube URLs inside HTML anchor (`a`) elements.
- **Embedded video extraction:** Finds YouTube URLs inside iframe (`iframe`) elements.
- **YouTube URL validation:** Checks whether extracted URLs belong to recognised YouTube domains and rejects deceptive domains.
- **Video ID extraction:** Extracts video IDs from supported YouTube URL formats.
- **Duplicate detection:** Uses video IDs to identify URLs pointing to the same video, even when their URL formats differ.
- **Relative URL resolution:** Resolves relative URLs into complete URLs.
- **Direct URL recognition:** Recognises a YouTube video URL supplied directly as the input.

## Requirements

- Python 3 (developed and tested with Python 3.14.6).
- Requests
- BeautifulSoup4
- lxml

`urllib.parse` is part of Python's standard library and does not require separate installation.

The project's Python dependencies and their versions are specified in `requirements.txt`.

## Installation

Clone the repository:

```bash
git clone https://github.com/RedAlphaTM/youtube-link-extractor.git
cd youtube-link-extractor
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python3 main.py
```

Enter a webpage URL when prompted. The program will retrieve the webpage, search for YouTube links and print the results in your terminal.

## Limitations

The current implementation works with static HTML content.

It cannot reliably extract links that are added dynamically through JavaScript because Requests does not execute JavaScript. Support for JavaScript-rendered webpages is planned for a future development stage.

## Future Improvements

- Support for JavaScript-rendered webpages using browser automation.
- Improved extraction and handling of additional YouTube URL formats.
- Exporting extracted links to CSV.

## Author

[RedAlphaTM](https://github.com/RedAlphaTM)

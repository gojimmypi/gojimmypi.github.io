---
layout: post
title: "Run isolated Chrome instance"
permalink: /run-isolated-chrome-instance/
redirect_from:
  - /run-isolated-chome-instance/
description: "Running an isolated Chrome instance with a separate user data directory for web page troubleshooting."
date: '2026-09-30'
author: gojimmypi
tags:
- Chrome
- Isolated
- Windows
- PowerShell
- WIP
---

When troubleshooting web pages, it is often useful to run an isolated instance of Chrome so that you can test without extensions and other settings interfering with the page.


```
& "$env:ProgramFiles\Google\Chrome\Application\chrome.exe" `
     --user-data-dir="$env:TEMP\chrome-pandora-test" `
     --disable-background-media-suspend `
     "https://www.pandora.com"
```
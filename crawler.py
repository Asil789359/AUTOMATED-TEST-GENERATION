#!/usr/bin/env python3
"""
Crawler module for the Autonomous Test Generation Platform.

Uses Playwright to crawl web applications and extract page data.
"""

from playwright.sync_api import sync_playwright
from urllib.parse import urljoin, urlparse
from collections import deque
import time

def crawl_application(base_url, depth=2, max_pages=50):
    """
    Crawl the web application starting from base_url up to the given depth.

    Returns a dictionary of page data: {url: {'links': [...], 'forms': [...], 'buttons': [...], ...}}
    """
    crawled_data = {}
    visited = set()
    queue = deque([(base_url, 0)])  # (url, current_depth)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()

        while queue and len(crawled_data) < max_pages:
            current_url, current_depth = queue.popleft()

            if current_url in visited or current_depth > depth:
                continue

            visited.add(current_url)

            try:
                page = context.new_page()
                page.goto(current_url, timeout=30000)
                page.wait_for_load_state('networkidle')

                # Extract links
                links = page.query_selector_all('a[href]')
                link_urls = [urljoin(current_url, link.get_attribute('href')) for link in links if link.get_attribute('href')]

                # Extract forms
                forms = []
                form_elements = page.query_selector_all('form')
                for form in form_elements:
                    form_data = {
                        'action': urljoin(current_url, form.get_attribute('action') or ''),
                        'method': form.get_attribute('method') or 'GET',
                        'inputs': []
                    }
                    inputs = form.query_selector_all('input, select, textarea')
                    for inp in inputs:
                        form_data['inputs'].append({
                            'name': inp.get_attribute('name'),
                            'type': inp.get_attribute('type'),
                            'value': inp.get_attribute('value')
                        })
                    forms.append(form_data)

                # Extract buttons (for potential interactions)
                buttons = page.query_selector_all('button, input[type="submit"]')
                button_texts = [btn.inner_text() or btn.get_attribute('value') for btn in buttons]

                # Store page data
                crawled_data[current_url] = {
                    'title': page.title(),
                    'links': link_urls,
                    'forms': forms,
                    'buttons': button_texts,
                    'depth': current_depth
                }

                # Add new links to queue if within depth
                if current_depth < depth:
                    for link in link_urls:
                        if urlparse(link).netloc == urlparse(base_url).netloc and link not in visited:
                            queue.append((link, current_depth + 1))

                page.close()

            except Exception as e:
                print(f"Error crawling {current_url}: {e}")
                continue

        browser.close()

    return crawled_data
